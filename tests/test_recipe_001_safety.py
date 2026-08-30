import importlib.util
from pathlib import Path


MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "recipes"
    / "001-rohand-basic-control"
    / "src"
    / "normalize.py"
)
spec = importlib.util.spec_from_file_location("recipe_001_normalize", MODULE_PATH)
assert spec.loader is not None
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_safety_module_has_no_hardware_transport_dependency():
    source = MODULE_PATH.read_text()
    assert "serial" not in source.lower()
    assert "ohand" not in source.lower()
