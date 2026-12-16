import time
from collections import deque

def is_allowed(timestamps: deque[float], max_req: int, window_sec: int) -> bool:
    now = time.monotonic()
    while timestamps and timestamps[0] <= now - window_sec:
        timestamps.popleft()
    if len(timestamps) >= max_req:
        return False
    timestamps.append(now)
    return True

# Trigger live PR synchronize review
