from dataclasses import dataclass

import pytest

from physical_ai_toolbox.embodiments.rohand import (
    MODEL_PROFILES,
    SEMANTIC_ACTUATORS,
    ROHandModel,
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
