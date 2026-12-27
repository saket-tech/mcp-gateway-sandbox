import time

def compute_backoff_seconds(attempt: int, base: float = 0.5, cap: float = 10.0) -> float:
    if attempt < 0:
        raise ValueError("attempt must be non-negative")
    return min(cap, base * (2 ** attempt))

# verify live EC2 workflow
