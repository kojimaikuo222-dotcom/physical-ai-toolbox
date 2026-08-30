from enum import Enum


class MaturityLevel(str, Enum):
    STABLE_RECIPE = "stable-recipe"
    EXPERIMENTAL = "experimental"
    RESEARCH = "research"
    CONCEPT = "concept"


class EvidenceLevel(str, Enum):
    TESTED_BY_ME = "tested-by-me"
    PARTIALLY_TESTED = "partially-tested"
    UPSTREAM_DOCUMENTED = "upstream-documented"
    CONCEPT_ONLY = "concept-only"
