import hashlib
import hmac
import time


def verify_mux(raw_body: bytes, signature_header: str, secret: str,
               tolerance: int = 300, now: float | None = None) -> bool:
    """Return True if a Mux webhook is genuine and recent.

    raw_body is the request body exactly as received, before any JSON parsing.
    signature_header is the value of the Mux-Signature header: t=<timestamp>,v1=<hex>.
    """
    parts = {}
    for item in signature_header.split(","):
        key, _, value = item.strip().partition("=")
        parts.setdefault(key, []).append(value)
    timestamps = parts.get("t", [])
    signatures = parts.get("v1", [])
    if len(timestamps) != 1 or not timestamps[0].isdigit() or not signatures:
        return False

    signed_payload = timestamps[0].encode() + b"." + raw_body
    expected = hmac.new(secret.encode(), signed_payload, hashlib.sha256).hexdigest()
    if not any(hmac.compare_digest(expected, sig) for sig in signatures):
        return False

    age = (now if now is not None else time.time()) - int(timestamps[0])
    return age <= tolerance
