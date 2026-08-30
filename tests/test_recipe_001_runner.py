import importlib.util
from pathlib import Path

import pytest
import yaml


ROOT = Path(__file__).resolve().parents[1]
RUN_PATH = ROOT / "recipes" / "001-rohand-basic-control" / "src" / "run.py"
spec = importlib.util.spec_from_file_location("recipe_001_run", RUN_PATH)
assert spec.loader is not None
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


def test_dry_run_does_not_construct_or_connect_backend():
    calls = []

    def backend_factory(config):
        calls.append(config)
        raise AssertionError("dry-run must not construct a hardware backend")

    result = runner.run_dry_run(
        runner.RunConfig(model="AP001", port="/dev/cu.usbserial-1", hand_id=2),
        backend_factory=backend_factory,
    )

    assert result["mode"] == "dry-run"
    assert result["model"] == "AP001"
    assert calls == []


def test_run_config_requires_explicit_port_and_model():
    with pytest.raises(ValueError, match="port"):
        runner.RunConfig(model="AP001", port="", hand_id=2)
    with pytest.raises(ValueError, match="model"):
        runner.RunConfig(model="UNKNOWN", port="/dev/cu.usbserial-1", hand_id=2)


def test_recipe_metadata_declares_public_sdk_and_ap001_scope():
    recipe = yaml.safe_load((ROOT / "recipes/001-rohand-basic-control/recipe.yaml").read_text())
    assert recipe["hardware_verification_target"] == "ROHand AP001"
    assert recipe["hardware_pending"] == ["ROHand A002", "ROHand AP002"]
    assert recipe["upstream"][0]["name"] == "OHand Serial SDK"
    assert recipe["upstream"][0]["license"] == "BSD-3-Clause"


def test_limits_example_uses_approved_safety_values():
    limits = yaml.safe_load(
        (ROOT / "recipes/001-rohand-basic-control/config/limits.example.yaml").read_text()
    )
    assert limits["command_rate_hz"] == 20
    assert limits["max_normalized_step"] == 0.05
    assert limits["first_movement_step"] == 0.01
    assert limits["require_explicit_enable"] is True
    assert limits["emergency_stop_behavior"] == "hold"
