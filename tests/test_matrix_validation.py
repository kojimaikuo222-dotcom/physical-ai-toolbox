from pathlib import Path

import pytest

from physical_ai_toolbox.schemas.hardware import HardwareEntry
from physical_ai_toolbox.schemas.maturity import EvidenceLevel
from physical_ai_toolbox.validation.matrix import load_software_matrix, validate_unique_hardware


def test_duplicate_brand_model_rejected():
    a = HardwareEntry("hand", "ROHand", "AP002", EvidenceLevel.TESTED_BY_ME)
    b = HardwareEntry("hand", "rohand", "ap002", EvidenceLevel.CONCEPT_ONLY)
    with pytest.raises(ValueError):
        validate_unique_hardware([a, b])


def test_software_matrix_requires_license(tmp_path: Path):
    path = tmp_path / "software.yaml"
    path.write_text(
        """software:
  - name: X
    role: test
    upstream_url: https://example.com
    usage_class: reference
""",
        encoding="utf-8",
    )
    with pytest.raises(ValueError):
        load_software_matrix(path)
