import hashlib
import hmac
from datetime import datetime, timezone


def verify_twitch(headers: dict, raw_body: bytes, secret: str,
                  max_age: int = 600, now: datetime | None = None) -> bool:
    """Return True if a Twitch EventSub webhook is genuine and recent.

    headers maps header names to values. Names are matched without regard to case.
    raw_body is the request body exactly as received, before any JSON parsing.
    """
    h = {k.lower(): v for k, v in headers.items()}
    message_id = h.get("twitch-eventsub-message-id", "")
    timestamp = h.get("twitch-eventsub-message-timestamp", "")
    signature = h.get("twitch-eventsub-message-signature", "")
    if not (message_id and timestamp and signature):
        return False

    # Sign the header values exactly as sent. Don't parse and reformat the timestamp.
    message = message_id.encode() + timestamp.encode() + raw_body
    expected = "sha256=" + hmac.new(secret.encode(), message, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        return False

    # Twitch timestamps carry up to nine fractional digits. Python keeps six.
    whole, _, rest = timestamp.rstrip("Z").partition(".")
    sent = datetime.fromisoformat(whole + ("." + rest[:6] if rest else "")).replace(tzinfo=timezone.utc)
    age = ((now or datetime.now(timezone.utc)) - sent).total_seconds()
    return age <= max_age
