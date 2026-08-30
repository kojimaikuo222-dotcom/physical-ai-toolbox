"""Thin, side-effect-free ROHand profile and discovery boundary.

The optional OHand SDK adapter is added in a later task.  This module keeps
profile metadata and serial metadata discovery independent of any device I/O.
"""

from dataclasses import dataclass
from enum import StrEnum
import platform
from typing import Callable, Iterable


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
