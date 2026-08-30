import importlib.util
from pathlib import Path

import pytest

module_path = Path(__file__).resolve().parents[1] / "src" / "normalize.py"
spec = importlib.util.spec_from_file_location("normalize", module_path)
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)


def test_clamp_normalized():
    assert module.clamp_normalized(-0.1) == 0.0
    assert module.clamp_normalized(1.2) == 1.0
    assert module.clamp_normalized(0.4) == 0.4


def test_validate_normalized_logical_target_requires_six_finite_values():
    assert module.validate_normalized_logical_target([0.0, 0.5, 1.0, 0.2, 0.3, 0.4]) == (
        0.0,
        0.5,
        1.0,
        0.2,
        0.3,
        0.4,
    )
    with pytest.raises(ValueError, match="six"):
        module.validate_normalized_logical_target([0.0] * 5)
    with pytest.raises(ValueError, match="finite"):
        module.validate_normalized_logical_target([0.0, 0.5, float("nan"), 0.2, 0.3, 0.4])


def test_limit_normalized_logical_step_is_per_actuator():
    limited = module.limit_normalized_logical_step(
        previous=(0.5, 0.1, 0.9, 0.0, 1.0, 0.5),
        requested=(0.0, 0.3, 1.2, -0.2, 0.8, 0.5),
    )
    assert limited == pytest.approx((0.45, 0.15, 0.95, 0.0, 0.95, 0.5))


def test_first_movement_changes_only_selected_actuator_by_point_zero_one():
    target = module.first_movement_target((0.5,) * 6, actuator_index=1, direction=1)
    assert target == (0.5, 0.51, 0.5, 0.5, 0.5, 0.5)


def test_command_rate_and_enable_gate_are_explicit():
    with pytest.raises(ValueError, match="enabled"):
        module.require_explicit_enable(False)
    module.require_explicit_enable(True)
    with pytest.raises(ValueError, match="rate"):
        module.check_command_rate(last_timestamp=1.0, now=1.01, max_hz=20.0)


def test_hold_stop_replays_the_last_target_without_displacement():
    observed_target = (0.2, 0.4, 0.6, 0.8, 1.0, 0.0)
    assert module.hold_stop_target(observed_target) == observed_target
