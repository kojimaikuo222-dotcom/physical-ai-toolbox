"""Thin, side-effect-free ROHand profile and discovery boundary.

The optional OHand SDK adapter is added in a later task.  This module keeps
profile metadata and serial metadata discovery independent of any device I/O.
"""

import math
import platform
import time
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from enum import StrEnum
from typing import Protocol


class ROHandModel(StrEnum):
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

    def connect(self) -> DeviceIdentity:
        try:
            self._sdk = self._sdk_factory(self.config)
            protocol = self._sdk_call("HAND_GetProtocolVersion", self.config.hand_id)
            hardware = self._sdk_call("HAND_GetHardwareVersion", self.config.hand_id)
            firmware = self._sdk_call("HAND_GetFirmwareVersion", self.config.hand_id)
        except ROHandError:
            self._reset_connection()
            raise
        except Exception as exc:
            self._reset_connection()
            raise SdkError(str(exc)) from exc

        profile = MODEL_PROFILES[self.config.model]
        if str(protocol) != profile.protocol_generation or str(hardware) != self.config.model.value:
            self._reset_connection()
            raise SdkError(
                f"identity mismatch: expected {profile.protocol_generation}/{self.config.model.value}, "
                f"got {protocol}/{hardware}"
            )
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
        self._enabled = True

    def write_positions(self, normalized_logical_targets: tuple[float, ...]) -> None:
        self._require_connected()
        if not self._state_known:
            raise BackendStateError("writes require a known state")
        if not self._enabled:
            raise BackendStateError("writes require explicit enable")
        values = _validated_normalized_positions(normalized_logical_targets)
        logical_targets = [round(value * 65535) for value in values]
        try:
            result = self._sdk_call(
                "HAND_SetFingerPosAll",
                self.config.hand_id,
                logical_targets,
                self.config.command_speed,
            )
        except Exception as exc:
            self._enabled = False
            raise SdkError(str(exc)) from exc
        if result not in (None, 0, True):
            self._enabled = False
            raise SdkError(f"position write failed: result={result!r}")

    def close(self) -> None:
        self._reset_connection()

    def _require_connected(self) -> None:
        if self._sdk is None or self.identity is None:
            raise BackendStateError("backend is not identity-verified")

    def _sdk_call(self, method_name: str, *args: object) -> object:
        if self._sdk is None:
            raise BackendStateError("backend is not connected")
        method = getattr(self._sdk, method_name, None)
        if method is None:
            raise SdkError(f"public SDK method is unavailable: {method_name}")
        return method(*args)

    def _reset_connection(self) -> None:
        sdk = self._sdk
        if sdk is not None:
            close = getattr(sdk, "close", None)
            if close is not None:
                close()
        self._sdk = None
        self.identity = None
        self._state_known = False
        self._enabled = False


def _default_sdk_factory(config: ROHandConfig) -> object:
    """Construct the public SDK lazily; importing this module remains side-effect free."""
    try:
        import ohand_serial_sdkpy
    except ImportError as exc:
        raise SdkError("install the optional 'rohand' dependency to use the SDK backend") from exc
    factory = getattr(ohand_serial_sdkpy, "SerialCtrl", None)
    if factory is None:
        raise SdkError("installed OHand SDK does not expose public SerialCtrl")
    return factory(config.port, config.baudrate, config.master_id)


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
