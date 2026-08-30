"""Software-only Recipe 001 runner.

The default path is dry-run.  Hardware construction is an explicit later
operation and is intentionally not performed by this module's dry-run API.
"""

from dataclasses import dataclass

from physical_ai_toolbox.embodiments.rohand import MODEL_PROFILES, ROHandModel


@dataclass(frozen=True)
class RunConfig:
    model: str
    port: str
    hand_id: int

    def __post_init__(self) -> None:
        try:
            model = ROHandModel(self.model)
        except ValueError as exc:
            choices = ", ".join(item.value for item in MODEL_PROFILES)
            raise ValueError(f"model must be one of {choices}") from exc
        if not self.port.strip():
            raise ValueError("port must be explicitly supplied")
        if not 0 <= self.hand_id <= 255:
            raise ValueError("hand_id must be between 0 and 255")
        object.__setattr__(self, "model", model.value)


def run_dry_run(config: RunConfig, *, backend_factory=None) -> dict[str, object]:
    """Validate configuration and return a structured result without device I/O."""
    del backend_factory
    return {
        "mode": "dry-run",
        "model": config.model,
        "port": config.port,
        "hand_id": config.hand_id,
        "hardware_accessed": False,
    }
