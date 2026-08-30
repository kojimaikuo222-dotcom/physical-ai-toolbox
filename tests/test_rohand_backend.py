from dataclasses import dataclass

import pytest

from physical_ai_toolbox.embodiments.rohand import (
    MODEL_PROFILES,
    SEMANTIC_ACTUATORS,
    BackendStateError,
    DeviceIdentity,
    OHandSdkBackend,
    ROHandConfig,
    ROHandModel,
    ROHandState,
    SdkError,
    SerialCandidate,
    list_serial_candidates,
)


@dataclass
class PortInfo:
    device: str
    description: str = "USB serial"
    hwid: str = "USB VID:PID=1234:5678"
    vid: int | None = 0x1234
    pid: int | None = 0x5678
    serial_number: str | None = "ABC"
    location: str | None = "1-2"


def test_profiles_cover_three_models_and_six_semantic_actuators():
    assert set(MODEL_PROFILES) == {
        ROHandModel.A002,
        ROHandModel.AP001,
        ROHandModel.AP002,
    }
    assert SEMANTIC_ACTUATORS == (
        "thumb",
        "index",
        "middle",
        "ring",
        "little",
        "thumb_rotation",
    )
    assert MODEL_PROFILES[ROHandModel.AP001].physical_verification_target is True
    assert MODEL_PROFILES[ROHandModel.A002].physical_verification_target is False
    assert MODEL_PROFILES[ROHandModel.AP002].physical_verification_target is False


def test_discovery_maps_public_port_metadata_without_opening_port():
    opened = False

    def provider():
        nonlocal opened
        opened = True
        return [PortInfo("/dev/tty.usbserial-1")]

    candidates = list_serial_candidates(provider=provider, platform_name="Linux")

    assert opened is True  # provider is metadata enumeration, not a serial open
    assert candidates == (
        SerialCandidate(
            device="/dev/tty.usbserial-1",
            description="USB serial",
            hwid="USB VID:PID=1234:5678",
            vid=0x1234,
            pid=0x5678,
            serial_number="ABC",
            location="1-2",
        ),
    )


def test_macos_presents_callout_devices_first_but_does_not_select_one():
    candidates = list_serial_candidates(
        provider=lambda: [
            PortInfo("/dev/tty.usbserial-1"),
            PortInfo("/dev/cu.usbserial-1"),
        ],
        platform_name="Darwin",
    )

    assert [candidate.device for candidate in candidates] == [
        "/dev/cu.usbserial-1",
        "/dev/tty.usbserial-1",
    ]
    assert len(candidates) == 2


def test_discovery_rejects_missing_device_metadata():
    with pytest.raises(ValueError, match="device"):
        list_serial_candidates(provider=lambda: [PortInfo("")], platform_name="Linux")


class FakeSdk:
    def __init__(self, *, protocol="Gen2", hardware="AP001", read_error=None):
        self.protocol = protocol
        self.hardware = hardware
        self.read_error = read_error
        self.calls = []
        self.target = [1000, 2000, 3000, 4000, 5000, 6000]
        self.current = [900, 1900, 2900, 3900, 4900, 5900]

    def HAND_GetProtocolVersion(self, hand_id):
        self.calls.append(("protocol", hand_id))
        return self.protocol

    def HAND_GetHardwareVersion(self, hand_id):
        self.calls.append(("hardware", hand_id))
        return self.hardware

    def HAND_GetFirmwareVersion(self, hand_id):
        self.calls.append(("firmware", hand_id))
        return "1.0.0"

    def HAND_GetFingerPosAll(self, hand_id, target_pos, current_pos, motor_cnt, remote_err):
        self.calls.append(("read", hand_id))
        if self.read_error:
            raise self.read_error
        target_pos[:] = self.target
        current_pos[:] = self.current
        motor_cnt[:] = [6]
        return 0

    def HAND_SetFingerPosAll(self, hand_id, target_pos, speed):
        self.calls.append(("write", hand_id, list(target_pos), speed))
        return 0


def ap001_config():
    return ROHandConfig(model=ROHandModel.AP001, port="/dev/cu.usbserial-1", hand_id=2)


def test_sdk_backend_is_lazy_until_connect():
    created = []

    def factory(config):
        created.append(config)
        return FakeSdk()

    OHandSdkBackend(ap001_config(), sdk_factory=factory)
    assert created == []


def test_connect_reads_identity_and_returns_identity_record():
    sdk = FakeSdk()
    backend = OHandSdkBackend(ap001_config(), sdk_factory=lambda config: sdk)

    identity = backend.connect()

    assert identity == DeviceIdentity(
        model=ROHandModel.AP001,
        protocol_version="Gen2",
        hardware_version="AP001",
        firmware_version="1.0.0",
    )
    assert sdk.calls == [("protocol", 2), ("hardware", 2), ("firmware", 2)]


def test_protocol_or_model_mismatch_blocks_enablement():
    sdk = FakeSdk(protocol="Gen1", hardware="AP001")
    backend = OHandSdkBackend(ap001_config(), sdk_factory=lambda config: sdk)

    with pytest.raises(SdkError, match="mismatch"):
        backend.connect()
    with pytest.raises(BackendStateError, match="verified"):
        backend.enable_writes()


def test_read_state_converts_reported_target_and_current_positions():
    sdk = FakeSdk()
    backend = OHandSdkBackend(ap001_config(), sdk_factory=lambda config: sdk)
    backend.connect()

    state = backend.read_state()

    assert isinstance(state, ROHandState)
    assert state.target_logical_position == tuple(sdk.target)
    assert state.current_logical_position == tuple(sdk.current)
    assert state.target_normalized_logical_position[0] == pytest.approx(1000 / 65535)
    assert state.current_normalized_logical_position[0] == pytest.approx(900 / 65535)


def test_write_replays_reported_target_not_current_position():
    sdk = FakeSdk()
    backend = OHandSdkBackend(ap001_config(), sdk_factory=lambda config: sdk)
    backend.connect()
    state = backend.read_state()
    backend.enable_writes()

    backend.write_positions(state.target_normalized_logical_position)

    assert sdk.calls[-1] == ("write", 2, sdk.target, 1)
    assert sdk.target != sdk.current


def test_writes_require_known_state_and_explicit_enable():
    sdk = FakeSdk()
    backend = OHandSdkBackend(ap001_config(), sdk_factory=lambda config: sdk)
    backend.connect()
    with pytest.raises(BackendStateError, match="state"):
        backend.write_positions((0.5,) * 6)
    backend.read_state()
    with pytest.raises(BackendStateError, match="enable"):
        backend.write_positions((0.5,) * 6)


def test_sdk_read_error_clears_enablement():
    sdk = FakeSdk(read_error=RuntimeError("timeout"))
    backend = OHandSdkBackend(ap001_config(), sdk_factory=lambda config: sdk)
    backend.connect()

    with pytest.raises(SdkError, match="timeout"):
        backend.read_state()
    with pytest.raises(BackendStateError, match="state"):
        backend.enable_writes()


class ActualShapeSdk:
    """Fake with the public SDK's mutable-output signatures."""

    def __init__(self):
        self.calls = []

    def HAND_GetProtocolVersion(self, hand_id, major, minor, remote_err):
        self.calls.append("protocol")
        major[0], minor[0] = 3, 0
        return 0, major[0], minor[0]

    def HAND_GetHardwareVersion(self, hand_id, hw_type, hw_ver, boot_version, remote_err):
        self.calls.append("hardware")
        hw_type[0], hw_ver[0], boot_version[0] = 1, 1, 0x0100
        return 0, hw_type[0], hw_ver[0], boot_version[0]

    def HAND_GetFirmwareVersion(self, hand_id, major, minor, revision, remote_err):
        self.calls.append("firmware")
        major[0], minor[0], revision[0] = 1, 2, 3
        return 0, major[0], minor[0], revision[0]

    def HAND_GetFingerPosAll(self, hand_id, target_pos, current_pos, motor_cnt, remote_err):
        self.calls.append("read")
        target_pos[:] = [1000, 2000, 3000, 4000, 5000, 6000]
        current_pos[:] = [900, 1900, 2900, 3900, 4900, 5900]
        motor_cnt[0] = 6
        return 0, target_pos, current_pos


def test_adapter_accepts_public_sdk_mutable_output_signatures():
    sdk = ActualShapeSdk()
    backend = OHandSdkBackend(ap001_config(), sdk_factory=lambda config: sdk)

    identity = backend.connect()
    state = backend.read_state()

    assert identity.protocol_version == "3.0"
    assert identity.hardware_version == "1:1:256"
    assert identity.firmware_version == "1.2.3"
    assert state.target_logical_position == (1000, 2000, 3000, 4000, 5000, 6000)
    assert sdk.calls == ["protocol", "hardware", "firmware", "read"]
