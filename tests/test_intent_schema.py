import pytest

from physical_ai_toolbox.schemas.intent import ContinuousIntent, DiscreteIntent, HandFrame


def test_hand_frame_is_source_agnostic():
    frame = HandFrame(
        timestamp_s=1.25,
        source="camera",
        keypoints_3d=((0.0, 0.0, 0.0),),
        confidence=0.9,
    )
    assert frame.source == "camera"


def test_discrete_intent_confidence_range():
    with pytest.raises(ValueError):
        DiscreteIntent(timestamp_s=1.0, label="pinch", confidence=1.2)


def test_continuous_intent_dimensions_match():
    with pytest.raises(ValueError):
        ContinuousIntent(
            timestamp_s=1.0,
            values=(0.1, 0.2),
            semantic_definition=("finger_flexion",),
            confidence=0.8,
        )
