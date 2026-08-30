import math
from collections.abc import Iterable


ACTUATOR_COUNT = 6
DEFAULT_MAX_STEP = 0.05
FIRST_MOVEMENT_STEP = 0.01
DEFAULT_MAX_RATE_HZ = 20.0


def clamp_normalized(value: float) -> float:
    """Clamp a normalized command into the closed interval [0, 1]."""
    return min(1.0, max(0.0, value))


def validate_normalized_logical_target(
    values: Iterable[float],
    actuator_count: int = ACTUATOR_COUNT,
) -> tuple[float, ...]:
    """Validate and freeze a normalized logical target vector."""
    target = tuple(values)
    if len(target) != actuator_count:
        raise ValueError(f"target must contain exactly six actuator values, got {len(target)}")
    if not all(math.isfinite(value) for value in target):
        raise ValueError("target values must be finite")
    return target


def limit_normalized_logical_step(
    previous: Iterable[float],
    requested: Iterable[float],
    max_step: float = DEFAULT_MAX_STEP,
) -> tuple[float, ...]:
    """Clamp each requested value and limit its change from the previous target."""
    old = validate_normalized_logical_target(previous)
    new = validate_normalized_logical_target(requested)
    if not math.isfinite(max_step) or max_step < 0:
        raise ValueError("max_step must be a finite non-negative value")
    return tuple(
        min(1.0, max(0.0, min(old_value + max_step, max(old_value - max_step, value))))
        for old_value, value in zip(old, new, strict=True)
    )


def first_movement_target(
    starting_target: Iterable[float],
    actuator_index: int,
    direction: int,
    step: float = FIRST_MOVEMENT_STEP,
) -> tuple[float, ...]:
    """Create the conservative first movement target for one actuator."""
    target = list(validate_normalized_logical_target(starting_target))
    if not 0 <= actuator_index < ACTUATOR_COUNT:
        raise ValueError("actuator_index must identify one of six actuators")
    if direction not in (-1, 1):
        raise ValueError("direction must be -1 or 1")
    if not math.isfinite(step) or step < 0:
        raise ValueError("step must be a finite non-negative value")
    target[actuator_index] = clamp_normalized(target[actuator_index] + direction * step)
    return tuple(target)


def require_explicit_enable(enabled: bool) -> None:
    """Require the caller to explicitly enable physical writes."""
    if not enabled:
        raise ValueError("physical writes require explicitly enabled state")


def check_command_rate(
    last_timestamp: float,
    now: float,
    max_hz: float = DEFAULT_MAX_RATE_HZ,
) -> None:
    """Reject commands that exceed the configured sustained command rate."""
    if not math.isfinite(max_hz) or max_hz <= 0:
        raise ValueError("max_hz must be a finite positive value")
    if not math.isfinite(last_timestamp) or not math.isfinite(now):
        raise ValueError("timestamps must be finite")
    if now - last_timestamp < 1.0 / max_hz:
        raise ValueError("command rate exceeds configured rate")


def hold_stop_target(observed_target: Iterable[float]) -> tuple[float, ...]:
    """Return the reported target for a no-displacement hold/stop command."""
    return validate_normalized_logical_target(observed_target)
