---
id: guide.verify-webhook-signatures
title: Verify a webhook signature
doc_type: how-to
platform: cross-platform
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: false
source: "https://www.mux.com/docs/core/verify-webhook-signatures"
related:
  - concept.webhook-security-models
  - error.signature-verification-failures
  - guide.handle-twitch-challenge
  - guide.test-webhooks-locally
summary: Check that a Mux or Twitch webhook is genuine and recent before you act on it, in Python or Node.
---

# Verify a webhook signature

Before your server acts on a webhook, check that the platform sent it and that nobody changed it. This guide gives you one function per platform, in Python and Node. Every function here runs in CI against 20 test vectors, so the code on this page is the code that passed.

You need:

- The signing secret. For Mux, copy it when you create the webhook. For Twitch, it's the `secret` you sent when you created the subscription.
- The raw request body, as bytes, before any JSON parsing.

## Step 1: Get the raw body

Most frameworks parse JSON for you. Turn that off for your webhook route, or read the raw bytes first.

- Flask: `request.get_data()`
- FastAPI: `await request.body()`
- Express: `express.raw({ type: 'application/json' })` on the webhook route
- Next.js route handlers: `await request.text()`

## Step 2: Verify a Mux webhook

Mux sends `Mux-Signature: t=<timestamp>,v1=<hex>`. Sign the timestamp, a `.` and the raw body, then compare.

Python:

<!-- snippet: snippets/python/verify_mux.py -->
```python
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
```

The function accepts any matching `v1` value, as the Mux SDK does, and rejects events older than 5 minutes, which matches the SDK's default.

## Step 3: Verify a Twitch webhook

Twitch sends the signature in `Twitch-Eventsub-Message-Signature` as `sha256=<hex>`. Sign the message ID header, then the timestamp header, then the raw body.

Python:

<!-- snippet: snippets/python/verify_twitch.py -->
```python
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
```

Twitch doesn't set an age limit. This function uses 10 minutes. Change `max_age` to suit your system.

## Step 4: Or use Node

Both functions in one module, using only `node:crypto`:

<!-- snippet: snippets/node/verify.mjs -->
```javascript
import { createHmac, timingSafeEqual } from 'node:crypto';

function safeEqual(a, b) {
  const x = Buffer.from(a);
  const y = Buffer.from(b);
  return x.length === y.length && timingSafeEqual(x, y);
}

// Return true if a Mux webhook is genuine and recent.
// rawBody is the request body exactly as received, as a Buffer or string.
// signatureHeader is the Mux-Signature header: t=<timestamp>,v1=<hex>.
export function verifyMux(rawBody, signatureHeader, secret, { tolerance = 300, now = Date.now() / 1000 } = {}) {
  const timestamps = [];
  const signatures = [];
  for (const item of signatureHeader.split(',')) {
    const [key, ...rest] = item.trim().split('=');
    if (key === 't') timestamps.push(rest.join('='));
    if (key === 'v1') signatures.push(rest.join('='));
  }
  if (timestamps.length !== 1 || !/^\d+$/.test(timestamps[0]) || signatures.length === 0) return false;

  const expected = createHmac('sha256', secret)
    .update(`${timestamps[0]}.`)
    .update(rawBody)
    .digest('hex');
  if (!signatures.some((sig) => safeEqual(expected, sig))) return false;

  return now - Number(timestamps[0]) <= tolerance;
}

// Return true if a Twitch EventSub webhook is genuine and recent.
// headers is an object of request headers. Names are matched without regard to case.
export function verifyTwitch(headers, rawBody, secret, { maxAge = 600, now = Date.now() } = {}) {
  const h = Object.fromEntries(Object.entries(headers).map(([k, v]) => [k.toLowerCase(), v]));
  const id = h['twitch-eventsub-message-id'];
  const timestamp = h['twitch-eventsub-message-timestamp'];
  const signature = h['twitch-eventsub-message-signature'];
  if (!id || !timestamp || !signature) return false;

  // Sign the header values exactly as sent. Don't parse and reformat the timestamp.
  const expected = 'sha256=' + createHmac('sha256', secret)
    .update(id + timestamp)
    .update(rawBody)
    .digest('hex');
  if (!safeEqual(expected, signature)) return false;

  return (now - Date.parse(timestamp)) / 1000 <= maxAge;
}
```

## Step 5: Reject what fails

If a function returns false, respond with a 4xx status and do nothing else. Twitch's own example returns 403. Don't log the secret, and don't tell the caller which check failed.

## Check your own code

Run your function against the same vectors this repo uses:

```bash
python scripts/make_vectors.py      # writes tests/vectors.json
python -m pytest tests/test_snippets.py
```

The vectors cover a tampered body, a re-serialized body, a wrong secret, a stale timestamp, a missing signature and, for Twitch, a timestamp that was reformatted before signing.

## Related

- [How Mux and Twitch sign webhooks](../concepts/webhook-security-models.md)
- [Signature verification failures](../errors/signature-verification-failures.md)
- [Answer the Twitch verification challenge](handle-twitch-challenge.md)
