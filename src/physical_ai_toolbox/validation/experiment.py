from pathlib import Path

import yaml


ALLOWED_RESULT_STATUS = {
    "planned", "running", "positive", "negative", "mixed", "exploratory", "invalid"
}


def validate_experiment_file(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    required = ["id", "date", "title", "question", "result_status"]
    for field in required:
        if not str(data.get(field, "")).strip():
            raise ValueError(f"missing required experiment field: {field}")
    if data["result_status"] not in ALLOWED_RESULT_STATUS:
        raise ValueError(f"invalid result_status: {data['result_status']}")
    if data["result_status"] != "exploratory" and not str(data.get("hypothesis", "")).strip():
        raise ValueError("hypothesis required unless exploratory")
    return data
