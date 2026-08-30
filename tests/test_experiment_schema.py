import pytest

from physical_ai_toolbox.schemas.experiment import ExperimentMetadata, ResultStatus


def test_non_exploratory_experiment_requires_hypothesis():
    with pytest.raises(ValueError):
        ExperimentMetadata(
            experiment_id="x",
            date="2026-08-30",
            title="x",
            question="Does it work?",
            hypothesis=None,
            result_status=ResultStatus.PLANNED,
        )


def test_exploratory_experiment_may_omit_hypothesis():
    item = ExperimentMetadata(
        experiment_id="x",
        date="2026-08-30",
        title="x",
        question="What happens?",
        hypothesis=None,
        result_status=ResultStatus.EXPLORATORY,
    )
    assert item.result_status == ResultStatus.EXPLORATORY
