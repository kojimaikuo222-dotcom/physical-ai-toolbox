from math import dist, sqrt

Point3 = tuple[float, float, float]


def _require_points(points: tuple[Point3, ...], minimum: int) -> None:
    if len(points) < minimum:
        raise ValueError(f"at least {minimum} points are required")
    if any(len(point) != 3 for point in points):
        raise ValueError("trajectory points must be 3D")


def path_length(points: tuple[Point3, ...]) -> float:
    """Return total Euclidean trajectory length."""
    _require_points(points, 2)
    return sum(dist(a, b) for a, b in zip(points, points[1:]))


def path_length_ratio(points: tuple[Point3, ...]) -> float:
    """Return traveled path length divided by start-to-end displacement."""
    _require_points(points, 2)
    displacement = dist(points[0], points[-1])
    if displacement == 0:
        raise ValueError("path length ratio is undefined for zero net displacement")
    return path_length(points) / displacement


def rms_jerk(points: tuple[Point3, ...], dt_s: float) -> float:
    """Return RMS jerk magnitude using uniform finite differences.

    This is a deliberately transparent baseline metric. For non-uniformly sampled data,
    resample a derived trajectory or use a timestamp-aware estimator and preserve raw data.
    """
    _require_points(points, 4)
    if dt_s <= 0:
        raise ValueError("dt_s must be positive")

    velocities = tuple(
        tuple((b[i] - a[i]) / dt_s for i in range(3))
        for a, b in zip(points, points[1:])
    )
    accelerations = tuple(
        tuple((b[i] - a[i]) / dt_s for i in range(3))
        for a, b in zip(velocities, velocities[1:])
    )
    jerks = tuple(
        tuple((b[i] - a[i]) / dt_s for i in range(3))
        for a, b in zip(accelerations, accelerations[1:])
    )
    squared_magnitudes = [sum(component * component for component in jerk) for jerk in jerks]
    return sqrt(sum(squared_magnitudes) / len(squared_magnitudes))


def temporal_jitter_ms(timestamps_s: tuple[float, ...]) -> float:
    """Return population standard deviation of adjacent sample intervals in milliseconds."""
    if len(timestamps_s) < 3:
        raise ValueError("at least three timestamps are required")
    intervals_ms = tuple(
        (b - a) * 1000.0 for a, b in zip(timestamps_s, timestamps_s[1:])
    )
    if any(interval <= 0 for interval in intervals_ms):
        raise ValueError("timestamps must be strictly increasing")
    mean = sum(intervals_ms) / len(intervals_ms)
    variance = sum((interval - mean) ** 2 for interval in intervals_ms) / len(intervals_ms)
    return sqrt(variance)
