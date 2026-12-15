---
id: concept.webhook-envelopes
title: Webhook envelopes on Mux and Twitch
doc_type: concept
platform: cross-platform
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: false
source: "https://github.com/muxinc/mux-node-sdk/blob/main/src/resources/webhooks/webhooks.ts"
related:
  - concept.webhook-security-models
  - guide.verify-webhook-signatures
summary: Where to find the event type, the event ID and the payload in each platform's webhook body.
---

# Webhook envelopes on Mux and Twitch

Every webhook body wraps the event in an envelope. The envelope tells you what happened and to which object. Your handler reads the envelope first and routes on it.

| You need | Mux | Twitch EventSub |
|---|---|---|
| The event type | `type`, such as `video.asset.ready` | `subscription.type` plus `subscription.version`, or the `Twitch-Eventsub-Subscription-Type` header |
| A key for skipping duplicates | `id` | the `Twitch-Eventsub-Message-Id` header |
| The object the event is about | `object.type` and `object.id` | fields inside `event`, such as `broadcaster_user_id` |
| The payload | `data` | `event` |
| When it happened | `created_at` | event-specific fields, such as `followed_at` |

## Mux

Mux uses one envelope for every event. The SDK declares these fields as required on all 197 event types:

```json
{
  "type": "video.asset.ready",
  "id": "a3f1c9e2-0000-4000-8000-000000000000",
  "created_at": "2026-12-15T00:00:00.000000Z",
  "object": { "type": "asset", "id": "..." },
  "environment": { "name": "Development", "id": "..." },
  "data": { "...": "the asset, upload or live stream" },
  "attempts": []
}
```

The Mux CLI's example events also carry `request_id`, `accessor` and `accessor_source`, which the SDK types don't declare. See [Contract check results](../reference/contract-findings.md).

## Twitch

Twitch splits the envelope between headers and body. The message type, message ID and timestamp arrive as headers. The body holds the subscription and the event:

```json
{
  "subscription": {
    "id": "...", "status": "enabled", "type": "channel.follow", "version": "2",
    "condition": { "broadcaster_user_id": "12826" },
    "transport": { "method": "webhook", "callback": "https://example.com/webhooks/twitch" },
    "created_at": "2026-12-15T00:00:00.000000000Z", "cost": 0
  },
  "event": { "...": "depends on the subscription type" }
}
```

A Twitch subscription type has a version, and versions can change the payload. `channel.update` has a version 1 and a version 2 in the Twitch CLI, and each has its own page here. Route on type and version together.

One Twitch type breaks the pattern. In the Twitch CLI, `drop.entitlement.grant` sends an `events` array instead of a single `event`.
