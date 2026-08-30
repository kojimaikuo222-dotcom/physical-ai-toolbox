"""Thin, side-effect-free ROHand profile and discovery boundary.

The optional OHand SDK adapter is added in a later task.  This module keeps
profile metadata and serial metadata discovery independent of any device I/O.
"""

import math
import platform
import time
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from enum import Enum
from typing import Protocol


class ROHandModel(str, Enum):
    A002 = "A002"
    AP001 = "AP001"
    AP002 = "AP002"


SEMANTIC_ACTUATORS = (
    "thumb",
    "index",
    "middle",
    "ring",
    "little",
    "thumb_rotation",
)


@dataclass(frozen=True)
class ROHandProfile:
    model: ROHandModel
    protocol_generation: str
    actuator_names: tuple[str, ...]
    physical_verification_target: bool = False


MODEL_PROFILES = {
    ROHandModel.A002: ROHandProfile(
        model=ROHandModel.A002,
        protocol_generation="Gen1",
        actuator_names=SEMANTIC_ACTUATORS,
    ),
    ROHandModel.AP001: ROHandProfile(
        model=ROHandModel.AP001,
        protocol_generation="Gen2",
        actuator_names=SEMANTIC_ACTUATORS,
        physical_verification_target=True,
    ),
    ROHandModel.AP002: ROHandProfile(
        model=ROHandModel.AP002,
        protocol_generation="Gen2",
        actuator_names=SEMANTIC_ACTUATORS,
    ),
}


class ROHandError(RuntimeError):
    """Base error for the semantic adapter boundary."""


class SdkError(ROHandError):
    """The public SDK returned an error or invalid response."""


class BackendStateError(ROHandError):
    """The requested operation is unsafe for the current backend state."""


@dataclass(frozen=True)
class SerialCandidate:
    device: str
    description: str
    hwid: str
    vid: int | None
    pid: int | None
    serial_number: str | None
    location: str | None


PortProvider = Callable[[], Iterable[object]]


@dataclass(frozen=True)
class ROHandConfig:
    model: ROHandModel
    port: str
    baudrate: int = 115200
    hand_id: int = 2
    master_id: int = 1
    command_speed: int = 1

    def __post_init__(self) -> None:
        if not isinstance(self.model, ROHandModel):
            object.__setattr__(self, "model", ROHandModel(self.model))
        if not self.port.strip():
            raise ValueError("port must be an explicit non-empty device path")
        if self.baudrate <= 0 or not 0 <= self.hand_id <= 255 or not 0 <= self.master_id <= 255:
            raise ValueError("serial and device IDs must be in valid positive ranges")
        if not 1 <= self.command_speed <= 255:
            raise ValueError("command_speed must be between 1 and 255")


@dataclass(frozen=True)
class DeviceIdentity:
    model: ROHandModel
    protocol_version: str
    hardware_version: str
    firmware_version: str


@dataclass(frozen=True)
class ROHandState:
    target_logical_position: tuple[int, ...]
    current_logical_position: tuple[int, ...]
    target_normalized_logical_position: tuple[float, ...]
    current_normalized_logical_position: tuple[float, ...]
    timestamp: float


class ROHandBackend(Protocol):
    def connect(self) -> DeviceIdentity: ...

    def read_state(self) -> ROHandState: ...

    def write_positions(self, normalized_logical_targets: tuple[float, ...]) -> None: ...

    def close(self) -> None: ...


SdkFactory = Callable[[ROHandConfig], object]


class OHandSdkBackend:
    """Adapter around the public OHand SDK with explicit safety state."""

    def __init__(self, config: ROHandConfig, sdk_factory: SdkFactory | None = None):
        self.config = config
        self._sdk_factory = sdk_factory or _default_sdk_factory
        self._sdk: object | None = None
        self.identity: DeviceIdentity | None = None
        self._state_known = False
        self._enabled = False
        self._model_verified = False

    def connect(self) -> DeviceIdentity:
        try:
            self._sdk = self._sdk_factory(self.config)
            protocol, protocol_generation = self._read_protocol_version()
            hardware, hardware_model = self._read_hardware_version()
            firmware = self._read_firmware_version()
        except ROHandError:
            self._reset_connection()
            raise
        except Exception as exc:
            self._reset_connection()
            raise SdkError(str(exc)) from exc

        profile = MODEL_PROFILES[self.config.model]
        if protocol_generation != profile.protocol_generation:
            self._reset_connection()
            raise SdkError(
                f"identity mismatch: expected {profile.protocol_generation}, got {protocol}"
            )
        self._model_verified = hardware_model
        self.identity = DeviceIdentity(
            model=self.config.model,
            protocol_version=str(protocol),
            hardware_version=str(hardware),
            firmware_version=str(firmware),
        )
        return self.identity

    def read_state(self) -> ROHandState:
        self._require_connected()
        target = [0] * len(SEMANTIC_ACTUATORS)
        current = [0] * len(SEMANTIC_ACTUATORS)
        motor_count = [len(SEMANTIC_ACTUATORS)]
        remote_error: list[object] = []
        try:
            result = self._sdk_call(
                "HAND_GetFingerPosAll",
                self.config.hand_id,
                target,
                current,
                motor_count,
                remote_error,
            )
        except Exception as exc:
            self._state_known = False
            self._enabled = False
            raise SdkError(str(exc)) from exc
        if isinstance(result, tuple):
            result = result[0]
        if result not in (None, 0, True) or remote_error:
            self._state_known = False
            self._enabled = False
            raise SdkError(f"state read failed: result={result!r}, remote_error={remote_error!r}")
        target_values = _validated_logical_positions(target)
        current_values = _validated_logical_positions(current)
        state = ROHandState(
            target_logical_position=target_values,
            current_logical_position=current_values,
            target_normalized_logical_position=_normalized(target_values),
            current_normalized_logical_position=_normalized(current_values),
            timestamp=time.monotonic(),
        )
        self._state_known = True
        return state

    def enable_writes(self) -> None:
        self._require_connected()
        if not self._state_known:
            raise BackendStateError("writes require a known state")
        if not self._model_verified:
            raise BackendStateError("writes require verified hardware model")
        self._enabled = True

    def write_positions(self, normalized_logical_targets: tuple[float, ...]) -> None:
        self._require_connected()
        if not self._state_known:
            raise BackendStateError("writes require a known state")
        if not self._model_verified:
            raise BackendStateError("writes require verified hardware model")
        if not self._enabled:
            raise BackendStateError("writes require explicit enable")
        values = _validated_normalized_positions(normalized_logical_targets)
        logical_targets = [round(value * 65535) for value in values]
        try:
            try:
                result = self._sdk_call(
                    "HAND_SetFingerPosAll",
                    self.config.hand_id,
                    logical_targets,
                    self.config.command_speed,
                )
            except TypeError:
                result = self._sdk_call(
                    "HAND_SetFingerPosAll",
                    self.config.hand_id,
                    logical_targets,
                    [self.config.command_speed] * len(SEMANTIC_ACTUATORS),
                    len(SEMANTIC_ACTUATORS),
                    [],
                )
        except Exception as exc:
            self._enabled = False
            raise SdkError(str(exc)) from exc
        if result not in (None, 0, True):
            self._enabled = False
            raise SdkError(f"position write failed: result={result!r}")

    def close(self) -> None:
        self._reset_connection()

    def _read_protocol_version(self) -> tuple[str, str]:
        method = self._sdk_method("HAND_GetProtocolVersion")
        try:
            result = method(self.config.hand_id)
            if isinstance(result, str):
                return result, result
        except TypeError:
            pass
        major = [0]
        minor = [0]
        remote_error: list[object] = []
        result = method(self.config.hand_id, major, minor, remote_error)
        error, values = _split_sdk_result(result, (major[0], minor[0]))
        if error not in (None, 0, True) or remote_error:
            raise SdkError(f"protocol version read failed: result={result!r}")
        major_value, minor_value = values
        version = f"{major_value}.{minor_value}"
        generation = "Gen2" if major_value >= 3 else "Gen1"
        return version, generation

    def _read_hardware_version(self) -> tuple[str, bool]:
        method = self._sdk_method("HAND_GetHardwareVersion")
        try:
            result = method(self.config.hand_id)
            if isinstance(result, str):
                return result, result == self.config.model.value
        except TypeError:
            pass
        hw_type = [0]
        hw_version = [0]
        boot_version = [0]
        remote_error: list[object] = []
        result = method(self.config.hand_id, hw_type, hw_version, boot_version, remote_error)
        error, values = _split_sdk_result(result, (hw_type[0], hw_version[0], boot_version[0]))
        if error not in (None, 0, True) or remote_error:
            raise SdkError(f"hardware version read failed: result={result!r}")
        type_value, version_value, boot_value = values
        return f"{type_value}:{version_value}:{boot_value}", False

    def _read_firmware_version(self) -> str:
        method = self._sdk_method("HAND_GetFirmwareVersion")
        try:
            result = method(self.config.hand_id)
            if isinstance(result, str):
                return result
        except TypeError:
            pass
        major = [0]
        minor = [0]
        revision = [0]
        remote_error: list[object] = []
        result = method(self.config.hand_id, major, minor, revision, remote_error)
        error, values = _split_sdk_result(result, (major[0], minor[0], revision[0]))
        if error not in (None, 0, True) or remote_error:
            raise SdkError(f"firmware version read failed: result={result!r}")
        major_value, minor_value, revision_value = values
        return f"{major_value}.{minor_value}.{revision_value}"

    def _require_connected(self) -> None:
        if self._sdk is None or self.identity is None:
            raise BackendStateError("backend is not identity-verified")

    def _sdk_call(self, method_name: str, *args: object) -> object:
        return self._sdk_method(method_name)(*args)

    def _sdk_method(self, method_name: str) -> Callable[..., object]:
        if self._sdk is None:
            raise BackendStateError("backend is not connected")
        method = getattr(self._sdk, method_name, None)
        if method is None:
            raise SdkError(f"public SDK method is unavailable: {method_name}")
        return method

    def _reset_connection(self) -> None:
        sdk = self._sdk
        if sdk is not None:
            close = getattr(sdk, "close", None)
            if close is not None:
                close()
            else:
                private_data = getattr(sdk, "get_private_data", lambda: None)()
                serial_close = getattr(private_data, "close", None)
                if serial_close is not None:
                    serial_close()
        self._sdk = None
        self.identity = None
        self._state_known = False
        self._enabled = False
        self._model_verified = False


def _default_sdk_factory(config: ROHandConfig) -> object:
    """Construct the public SDK lazily; importing this module remains side-effect free."""
    try:
        from ohand.constants import HAND_PROTOCOL_UART
        from ohand.interface.uart import (
            Serial_Init,
            delay_milli_seconds_impl,
            get_milli_seconds_impl,
            recv_data_impl,
            send_data_impl,
        )
        from ohand.OHandSerialAPI import OHandSerialAPI
    except ImportError as exc:
        raise SdkError("install the optional 'rohand' dependency to use the SDK backend") from exc
    serial_port = Serial_Init(port_name=config.port, baudrate=config.baudrate)
    if serial_port is None:
        raise SdkError(f"unable to open serial port {config.port}")
    sdk = OHandSerialAPI(
        serial_port,
        HAND_PROTOCOL_UART,
        config.master_id,
        send_data_impl,
        recv_data_impl,
    )
    sdk.HAND_SetTimerFunction(get_milli_seconds_impl, delay_milli_seconds_impl)
    sdk.HAND_SetCommandTimeOut(255)
    return sdk


def _split_sdk_result(result: object, values: tuple[object, ...]) -> tuple[object, tuple[object, ...]]:
    if isinstance(result, tuple) and result:
        return result[0], tuple(result[1:]) or values
    return result, values


def _validated_logical_positions(values: Iterable[object]) -> tuple[int, ...]:
    positions = tuple(values)
    if len(positions) != len(SEMANTIC_ACTUATORS):
        raise SdkError("state must contain six logical positions")
    if any(not isinstance(value, int) or not 0 <= value <= 65535 for value in positions):
        raise SdkError("logical positions must be integers in 0..65535")
    return positions


def _normalized(values: tuple[int, ...]) -> tuple[float, ...]:
    return tuple(value / 65535.0 for value in values)


def _validated_normalized_positions(values: Iterable[float]) -> tuple[float, ...]:
    positions = tuple(values)
    if len(positions) != len(SEMANTIC_ACTUATORS):
        raise ValueError("normalized logical target must contain six values")
    if any(not isinstance(value, (int, float)) or not math.isfinite(value) for value in positions):
        raise ValueError("normalized logical target values must be finite")
    if any(not 0.0 <= value <= 1.0 for value in positions):
        raise ValueError("normalized logical target values must be within 0..1")
    return positions


def list_serial_candidates(
    provider: PortProvider | None = None,
    platform_name: str | None = None,
) -> tuple[SerialCandidate, ...]:
    """Return serial metadata without opening or probing any candidate.

    ``provider`` is injectable for software-only tests.  The default import is
    delayed so the base package remains usable without pySerial/SDK extras.
    """

    if provider is None:
        from serial.tools import list_ports

        provider = list_ports.comports

    candidates = []
    for info in provider():
        device = str(getattr(info, "device", "") or "").strip()
        if not device:
            raise ValueError("serial candidate device must be non-empty")
        candidates.append(
            SerialCandidate(
                device=device,
                description=str(getattr(info, "description", "") or ""),
                hwid=str(getattr(info, "hwid", "") or ""),
                vid=getattr(info, "vid", None),
                pid=getattr(info, "pid", None),
                serial_number=getattr(info, "serial_number", None),
                location=getattr(info, "location", None),
            )
        )

    system = platform_name or platform.system()
    if system == "Darwin":
        candidates.sort(key=lambda candidate: (not candidate.device.startswith("/dev/cu."), candidate.device))
    else:
        candidates.sort(key=lambda candidate: candidate.device)
    return tuple(candidates)
