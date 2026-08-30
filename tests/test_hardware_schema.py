import pytest

from physical_ai_toolbox.schemas.hardware import HardwareEntry
from physical_ai_toolbox.schemas.maturity import EvidenceLevel


def test_hardware_requires_brand_and_model():
    item = HardwareEntry(
        category="dexterous-hand",
        brand="ROHand",
        model="AP002",
        evidence=EvidenceLevel.TESTED_BY_ME,
    )
    assert item.display_name == "ROHand AP002"


def test_empty_model_rejected():
    with pytest.raises(ValueError):
        HardwareEntry(
            category="dexterous-hand",
            brand="ROHand",
            model=" ",
            evidence=EvidenceLevel.CONCEPT_ONLY,
        )
