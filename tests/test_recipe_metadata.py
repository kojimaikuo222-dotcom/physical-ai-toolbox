from pathlib import Path

import yaml

from physical_ai_toolbox.schemas.maturity import MaturityLevel


REQUIRED_HEADINGS = [
    "Goal", "Why It Matters", "Hardware", "Software", "Architecture", "Installation",
    "Run", "Expected Result", "Metrics", "Known Limitations", "Safety",
    "Licenses and Upstream", "Experiment Result", "Next Experiment"
]


def test_all_numbered_recipe_metadata_is_valid():
    root = Path(__file__).resolve().parents[1] / "recipes"
    for path in sorted(root.glob("[0-9][0-9][0-9]-*/recipe.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert len(data["id"]) == 3 and data["id"].isdigit()
        assert data["maturity"] in {m.value for m in MaturityLevel}
        assert str(data["goal"]).strip()
        assert data.get("safety_level") not in {None, "", "none"}
        for upstream in data.get("upstream", []):
            assert upstream.get("url")
            assert upstream.get("license")


def test_all_numbered_recipe_readmes_have_required_headings():
    root = Path(__file__).resolve().parents[1] / "recipes"
    for path in sorted(root.glob("[0-9][0-9][0-9]-*/README.md")):
        text = path.read_text(encoding="utf-8")
        for heading in REQUIRED_HEADINGS:
            assert f"## {heading}" in text, f"{path}: missing {heading}"
