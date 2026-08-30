def clamp_normalized(value: float) -> float:
    """Clamp a normalized command into the closed interval [0, 1]."""
    return min(1.0, max(0.0, value))
