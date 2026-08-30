import math

import pytest

from physical_ai_toolbox.metrics.trajectory import (
    path_length,
    path_length_ratio,
    rms_jerk,
    temporal_jitter_ms,
)


def test_path_length_for_two_segments():
    points = ((0.0, 0.0, 0.0), (3.0, 0.0, 0.0), (3.0, 4.0, 0.0))
    assert path_length(points) == pytest.approx(7.0)


def test_path_length_ratio_is_one_for_straight_motion():
    points = ((0.0, 0.0, 0.0), (0.5, 0.0, 0.0), (1.0, 0.0, 0.0))
    assert path_length_ratio(points) == pytest.approx(1.0)


def test_path_length_ratio_rejects_zero_displacement():
    with pytest.raises(ValueError):
        path_length_ratio(((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)))


def test_constant_velocity_has_zero_rms_jerk():
    points = tuple((float(i), 0.0, 0.0) for i in range(6))
    assert rms_jerk(points, dt_s=1.0) == pytest.approx(0.0)


def test_temporal_jitter_zero_for_uniform_sampling():
    timestamps = (0.0, 0.1, 0.2, 0.3, 0.4)
    assert temporal_jitter_ms(timestamps) == pytest.approx(0.0, abs=1e-10)


def test_temporal_jitter_reports_interval_standard_deviation():
    timestamps = (0.0, 0.1, 0.21, 0.3)
    intervals_ms = (100.0, 110.0, 90.0)
    mean = sum(intervals_ms) / len(intervals_ms)
    expected = math.sqrt(sum((x - mean) ** 2 for x in intervals_ms) / len(intervals_ms))
    assert temporal_jitter_ms(timestamps) == pytest.approx(expected)
