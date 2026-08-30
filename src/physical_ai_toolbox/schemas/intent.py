from dataclasses import dataclass


def _validate_confidence(confidence: float) -> None:
    if not 0.0 <= confidence <= 1.0:
        raise ValueError("confidence must be within [0, 1]")


@dataclass(frozen=True)
class HandFrame:
    timestamp_s: float
    source: str
    keypoints_3d: tuple[tuple[float, float, float], ...]
    confidence: float
    joint_angles_rad: tuple[float, ...] | None = None
    wrist_pose_xyz_quat: tuple[float, float, float, float, float, float, float] | None = None

    def __post_init__(self) -> None:
        _validate_confidence(self.confidence)
        if not self.source.strip():
            raise ValueError("source must not be empty")
        for point in self.keypoints_3d:
            if len(point) != 3:
                raise ValueError("each keypoint must contain exactly x, y, z")


@dataclass(frozen=True)
class DiscreteIntent:
    timestamp_s: float
    label: str
    confidence: float

    def __post_init__(self) -> None:
        _validate_confidence(self.confidence)
        if not self.label.strip():
            raise ValueError("label must not be empty")


@dataclass(frozen=True)
class ContinuousIntent:
    timestamp_s: float
    values: tuple[float, ...]
    semantic_definition: tuple[str, ...]
    confidence: float

    def __post_init__(self) -> None:
        _validate_confidence(self.confidence)
        if len(self.values) != len(self.semantic_definition):
            raise ValueError("values and semantic_definition must have the same length")
