import argparse
import shutil
from datetime import datetime
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("slug")
args = parser.parse_args()

root = Path(__file__).resolve().parents[1]
slug = args.slug.strip().lower().replace(" ", "-")
if not slug or any(c not in "abcdefghijklmnopqrstuvwxyz0123456789-" for c in slug):
    raise SystemExit("slug must contain only lowercase letters, digits, and hyphens")

today = datetime.now().astimezone().date().isoformat()
out = root / "experiments" / f"{today}-{slug}"
if out.exists():
    raise SystemExit(f"already exists: {out}")
shutil.copytree(root / "experiments" / "_template", out)
yaml_path = out / "experiment.yaml"
text = yaml_path.read_text(encoding="utf-8").replace("YYYY-MM-DD-example", f"{today}-{slug}").replace("YYYY-MM-DD", today)
yaml_path.write_text(text, encoding="utf-8")
print(out)
