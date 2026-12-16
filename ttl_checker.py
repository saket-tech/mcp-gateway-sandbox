from datetime import datetime, timezone

def is_expired(expires_at_iso: str) -> bool:
    expires_at = datetime.fromisoformat(expires_at_iso)
    return datetime.now(timezone.utc) >= expires_at

# trigger gemini-flash-latest review
