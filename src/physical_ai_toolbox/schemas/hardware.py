from dataclasses import dataclass

from .maturity import EvidenceLevel


@dataclass(frozen=True)
class HardwareEntry:
    category: str
    brand: str
    model: str
    evidence: EvidenceLevel
    notes: str | None = None
    upstream_url: str | None = None

    def __post_init__(self) -> None:
        if not self.category.strip():
            raise ValueError("category must not be empty")
        if not self.brand.strip():
            raise ValueError("brand must not be empty")
        if not self.model.strip():
            raise ValueError("model must not be empty")

    @property
    def display_name(self) -> str:
        return f"{self.brand} {self.model}"
