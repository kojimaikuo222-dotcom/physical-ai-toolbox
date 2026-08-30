from dataclasses import dataclass, field
from enum import Enum


class ResultStatus(str, Enum):
    PLANNED = "planned"
    RUNNING = "running"
    POSITIVE = "positive"
    NEGATIVE = "negative"
    MIXED = "mixed"
    EXPLORATORY = "exploratory"
    INVALID = "invalid"


@dataclass(frozen=True)
class ExperimentMetadata:
    experiment_id: str
    date: str
    title: str
    question: str
    hypothesis: str | None
    hardware: tuple[str, ...] = field(default_factory=tuple)
    software_versions: tuple[str, ...] = field(default_factory=tuple)
    procedure: tuple[str, ...] = field(default_factory=tuple)
    metrics: tuple[str, ...] = field(default_factory=tuple)
    result_status: ResultStatus = ResultStatus.PLANNED
    limitations: tuple[str, ...] = field(default_factory=tuple)
    next_step: str = ""

    def __post_init__(self) -> None:
        if not self.question.strip():
            raise ValueError("question must not be empty")
        if self.result_status != ResultStatus.EXPLORATORY and not (self.hypothesis or "").strip():
            raise ValueError("hypothesis is required unless result_status is exploratory")
