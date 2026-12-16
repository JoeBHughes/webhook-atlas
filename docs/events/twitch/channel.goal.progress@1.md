---
id: twitch.event.channel.goal.progress@1
title: channel.goal.progress (version 1)
doc_type: event
platform: twitch
audience:
  - partner-engineer
api_version: "1"
lifecycle: current
owner: docs-platform
last_verified: 2026-12-16
generated: true
source: "https://github.com/twitchdev/twitch-cli/tree/fd7dac646eea56c9ac9c1d36893e611de855c21e/internal/events/types/goal"
related:
  - twitch.endpoints.eventsub.subscriptions
  - guide.verify-webhook-signatures
  - guide.handle-twitch-challenge
  - concept.webhook-envelopes
summary: Twitch EventSub subscription type channel.goal.progress, version 1.
---

# channel.goal.progress (version 1)

Twitch sends this EventSub notification to subscriptions of type `channel.goal.progress`, version `1`. The payload shape comes from the `GoalEventSubEvent` struct in the official Twitch CLI, since Twitch publishes no machine-readable EventSub schema.

## Payload: `event`

| Field | Type | Required | Description |
|---|---|---|---|
| `event.id` | string | Yes |  |
| `event.broadcaster_user_id` | string | Yes |  |
| `event.broadcaster_user_name` | string | Yes |  |
| `event.broadcaster_user_login` | string | Yes |  |
| `event.type` | string | Yes |  |
| `event.description` | string | Yes |  |
| `event.is_achieved` | boolean or null | No |  |
| `event.current_amount` | integer | Yes |  |
| `event.target_amount` | integer | Yes |  |
| `event.started_at` | string | Yes |  |
| `event.ended_at` | string or null | No |  |

Field descriptions aren't in the CLI source. Check the Twitch EventSub reference for meanings.

## Example

Generated from the CLI's Go structs with placeholder values. See `data/twitch/examples/`.

```json
{
  "subscription": {
    "id": "12826",
    "status": "enabled",
    "type": "channel.goal.progress",
    "version": "1",
    "condition": {
      "broadcaster_user_id": "12826"
    },
    "transport": {
      "method": "webhook",
      "callback": "https://example.com/webhooks/twitch"
    },
    "created_at": "2026-12-15T00:00:00.000000000Z",
    "cost": 0
  },
  "event": {
    "id": "12826",
    "broadcaster_user_id": "12826",
    "broadcaster_user_name": "ExampleStreamer",
    "broadcaster_user_login": "examplestreamer",
    "type": "example",
    "description": "example",
    "is_achieved": false,
    "current_amount": 100,
    "target_amount": 100,
    "started_at": "2026-12-15T00:00:00.000000000Z",
    "ended_at": "2026-12-15T00:00:00.000000000Z"
  }
}
```

## Related

- [Manage EventSub subscriptions](../../endpoints/twitch/eventsub-subscriptions.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
- [Answer the Twitch verification challenge](../../guides/handle-twitch-challenge.md)
- [Helix `/helix/goals`](../../endpoints/twitch/helix-goals.md)
