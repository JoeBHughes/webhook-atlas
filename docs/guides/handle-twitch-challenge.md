---
id: guide.handle-twitch-challenge
title: Answer the Twitch verification challenge
doc_type: how-to
platform: twitch
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: false
source: "https://dev.twitch.tv/docs/eventsub/handling-webhook-events"
related:
  - guide.verify-webhook-signatures
  - guide.subscribe-to-twitch-events
  - guide.build-a-webhook-receiver
summary: Prove to Twitch that you own your callback URL, so your EventSub subscription turns on.
---

# Answer the Twitch verification challenge

When you create a webhook subscription, Twitch doesn't start sending events right away. First it sends your callback URL one request with `Twitch-Eventsub-Message-Type: webhook_callback_verification` and a `challenge` string in the body. Your server proves it's listening by sending that string back. Until it does, the subscription stays in `webhook_callback_verification_pending`.

## What Twitch sends

```json
{
  "challenge": "pogchamp-kappa-360noscope-vohiyo",
  "subscription": {
    "id": "f1c2a387-161a-49f9-a165-0f21d7a4e1c4",
    "status": "webhook_callback_verification_pending",
    "type": "channel.follow",
    "version": "2",
    "condition": { "broadcaster_user_id": "12826", "moderator_user_id": "12826" },
    "transport": { "method": "webhook", "callback": "https://example.com/webhooks/twitch" },
    "created_at": "2026-12-15T00:00:00.000000000Z",
    "cost": 0
  }
}
```

## What to send back

1. Verify the signature first. The challenge is signed like every other message. See [Verify a webhook signature](verify-webhook-signatures.md).
2. Respond with status 200.
3. Put the challenge string in the body, exactly as received. Don't wrap it in JSON or quotes.
4. Set `Content-Type: text/plain` and a `Content-Length` that matches the string.
5. Respond within a few seconds.

Here's the handler from this repo's receiver:

<!-- snippet: snippets/python/receiver.py#handle_twitch -->
```python
def handle_twitch(self, raw_body):
    if not verify_twitch(dict(self.headers), raw_body, TWITCH_SECRET):
        return self.reply(403)
    kind = self.headers.get("Twitch-Eventsub-Message-Type")
    body = json.loads(raw_body)
    if kind == "webhook_callback_verification":
        # Return the challenge string as is: no JSON, no quotes.
        return self.reply(200, body["challenge"].encode())
    if kind == "revocation":
        work.put(("twitch-revocation", body))
        return self.reply(204)
    message_id = self.headers.get("Twitch-Eventsub-Message-Id")
    if message_id not in seen_ids:
        seen_ids.add(message_id)
        work.put(("twitch", body))
    self.reply(204)
```

The same handler also answers the two other message types. A `revocation` gets a 204, and the reason is in `subscription.status`: `user_removed`, `authorization_revoked`, `notification_failures_exceeded` or `version_removed`. A `notification` gets a 204 after the duplicate check.

## Common mistakes

| Symptom | Cause |
|---|---|
| Subscription stays pending | The response body is JSON, such as `{"challenge": "..."}`, or the string has quotes around it |
| Subscription stays pending | The route only accepts `notification` and returns 400 for other types |
| Anyone can enable subscriptions to your URL | The handler echoes the challenge without checking the signature |

## Try it locally

The Twitch CLI sends a signed challenge to your local server:

```bash
twitch event verify-subscription follow -F http://localhost:8000/webhooks/twitch -s twitch-test-secret-123
```

The `-s` secret must be 10 to 100 characters, the same rule Twitch applies.
