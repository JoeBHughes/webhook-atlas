---
id: guide.subscribe-to-twitch-events
title: Subscribe to Twitch events with a webhook
doc_type: how-to
platform: twitch
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: false
source: "https://dev.twitch.tv/docs/eventsub/manage-subscriptions/"
related:
  - twitch.endpoints.eventsub.subscriptions
  - guide.handle-twitch-challenge
  - guide.verify-webhook-signatures
summary: Create a Twitch EventSub webhook subscription, pass the verification challenge and confirm it's enabled.
---

# Subscribe to Twitch events with a webhook

Twitch only sends you events you subscribe to, one subscription per event type and channel. This guide subscribes to `channel.follow` version 2.

Before you start:

- Your receiver is running at a public HTTPS URL on port 443. Twitch rejects other ports and `localhost`.
- Your receiver answers the verification challenge. See [Answer the Twitch verification challenge](handle-twitch-challenge.md).
- You have an app access token. Webhook subscriptions fail with a user access token.

## Step 1: Pick a secret

Generate a random string of 10 to 100 ASCII characters. Twitch signs every message to this subscription with it. Don't reuse your client secret.

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

## Step 2: Create the subscription

```bash
curl -X POST https://api.twitch.tv/helix/eventsub/subscriptions \
  -H "Authorization: Bearer $APP_ACCESS_TOKEN" \
  -H "Client-Id: $CLIENT_ID" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "channel.follow",
    "version": "2",
    "condition": { "broadcaster_user_id": "1234", "moderator_user_id": "1234" },
    "transport": {
      "method": "webhook",
      "callback": "https://example.com/webhooks/twitch",
      "secret": "your-random-secret"
    }
  }'
```

The response shows the subscription with status `webhook_callback_verification_pending`. Twitch then sends the challenge to your callback.

Each subscription type needs its own `condition` fields. `channel.follow` version 2 needs both a broadcaster and a moderator. Check the Twitch EventSub reference for the type you want, and see this repo's [event reference](../index.md#events) for its payload.

## Step 3: Confirm it's enabled

```bash
curl https://api.twitch.tv/helix/eventsub/subscriptions \
  -H "Authorization: Bearer $APP_ACCESS_TOKEN" \
  -H "Client-Id: $CLIENT_ID"
```

Find your subscription and check that `status` is `enabled`. If it still says `webhook_callback_verification_pending`, see the common mistakes in [Answer the Twitch verification challenge](handle-twitch-challenge.md).

## Step 4: Watch for revocations

Twitch can revoke a subscription at any time and tells you with a `revocation` message. The reason is in `subscription.status`. If it's `notification_failures_exceeded`, your receiver responded too slowly too often. Fix the receiver, then create the subscription again.
