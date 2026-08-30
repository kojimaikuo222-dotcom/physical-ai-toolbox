from time import monotonic_ns


def monotonic_timestamp_s() -> float:
    """Return a monotonic host timestamp in seconds."""
    return monotonic_ns() / 1_000_000_000.0
