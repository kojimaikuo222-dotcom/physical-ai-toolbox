import importlib.util
from pathlib import Path

module_path = Path(__file__).resolve().parents[1] / "src" / "normalize.py"
spec = importlib.util.spec_from_file_location("normalize", module_path)
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)


def test_clamp_normalized():
    assert module.clamp_normalized(-0.1) == 0.0
    assert module.clamp_normalized(1.2) == 1.0
    assert module.clamp_normalized(0.4) == 0.4
