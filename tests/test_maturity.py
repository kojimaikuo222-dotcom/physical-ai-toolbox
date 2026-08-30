from physical_ai_toolbox.schemas.maturity import EvidenceLevel, MaturityLevel


def test_maturity_values_are_fixed():
    assert [x.value for x in MaturityLevel] == [
        "stable-recipe", "experimental", "research", "concept"
    ]


def test_evidence_values_are_fixed():
    assert [x.value for x in EvidenceLevel] == [
        "tested-by-me", "partially-tested", "upstream-documented", "concept-only"
    ]
