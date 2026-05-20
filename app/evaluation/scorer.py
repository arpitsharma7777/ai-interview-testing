def normalize_score(raw: float, max_score: float) -> float:
    if max_score <= 0:
        raise ValueError("max_score must be positive")
    if raw < 0 or raw > max_score:
        raise ValueError(f"raw must be between 0 and {max_score}")
    return round((raw / max_score) * 100, 2)