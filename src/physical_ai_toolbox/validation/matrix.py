from pathlib import Path
from urllib.parse import urlparse

import yaml

from physical_ai_toolbox.schemas.hardware import HardwareEntry
from physical_ai_toolbox.schemas.maturity import EvidenceLevel


def load_hardware_matrix(path: Path) -> list[HardwareEntry]:
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    items = []
    for item in raw.get("hardware", []):
        items.append(
            HardwareEntry(
                category=item["category"],
                brand=item["brand"],
                model=item["model"],
                evidence=EvidenceLevel(item["evidence"]),
                notes=item.get("notes"),
                upstream_url=item.get("upstream_url"),
            )
        )
    validate_unique_hardware(items)
    return items


def validate_unique_hardware(entries: list[HardwareEntry]) -> None:
    seen: set[tuple[str, str, str]] = set()
    for entry in entries:
        key = (entry.category.casefold(), entry.brand.casefold(), entry.model.casefold())
        if key in seen:
            raise ValueError(f"duplicate hardware entry: {entry.display_name}")
        seen.add(key)


def load_software_matrix(path: Path) -> list[dict]:
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    entries = raw.get("software", [])
    for entry in entries:
        for field in ("name", "role", "upstream_url", "code_license", "usage_class"):
            if not str(entry.get(field, "")).strip():
                raise ValueError(f"software entry missing {field}: {entry.get('name', '<unnamed>')}")
        parsed = urlparse(entry["upstream_url"])
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise ValueError(f"invalid upstream_url: {entry['upstream_url']}")
    return entries
