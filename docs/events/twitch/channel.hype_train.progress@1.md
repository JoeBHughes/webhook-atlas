---
id: twitch.event.channel.hype_train.progress@1
title: channel.hype_train.progress (version 1)
doc_type: event
platform: twitch
audience:
  - partner-engineer
api_version: "1"
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: true
source: "https://github.com/twitchdev/twitch-cli/tree/fd7dac646eea56c9ac9c1d36893e611de855c21e/internal/events/types/hype_train"
related:
  - twitch.endpoints.eventsub.subscriptions
  - guide.verify-webhook-signatures
  - guide.handle-twitch-challenge
  - concept.webhook-envelopes
summary: Twitch EventSub subscription type channel.hype_train.progress, version 1.
---

# channel.hype_train.progress (version 1)

Twitch sends this EventSub notification to subscriptions of type `channel.hype_train.progress`, version `1`. The payload shape comes from the `HypeTrainEventSubEvent` struct in the official Twitch CLI, since Twitch publishes no machine-readable EventSub schema.

## Payload: `event`

| Field | Type | Required | Description |
|---|---|---|---|
| `event.id` | string | Yes |  |
| `event.broadcaster_user_id` | string | Yes |  |
| `event.broadcaster_user_login` | string | Yes |  |
| `event.broadcaster_user_name` | string | Yes |  |
| `event.level` | integer | No |  |
| `event.total` | integer | Yes |  |
| `event.progress` | integer or null | No |  |
| `event.goal` | integer | No |  |
| `event.top_contributions` | array of ContributionData | Yes |  |
| `event.top_contributions.total` | integer | Yes |  |
| `event.top_contributions.type` | string | Yes |  |
| `event.top_contributions.user_id` | string | No |  |
| `event.top_contributions.user_name` | string | No |  |
| `event.top_contributions.user_login` | string | No |  |
| `event.last_contribution` | ContributionData | No |  |
| `event.last_contribution.total` | integer | Yes |  |
| `event.last_contribution.type` | string | Yes |  |
| `event.last_contribution.user_id` | string | No |  |
| `event.last_contribution.user_name` | string | No |  |
| `event.last_contribution.user_login` | string | No |  |
| `event.started_at` | string | No |  |
| `event.expires_at` | string | No |  |
| `event.ended_at` | string | No |  |
| `event.cooldown_ends_at` | string | No |  |

Field descriptions aren't in the CLI source. Check the Twitch EventSub reference for meanings.

## Example

Generated from the CLI's Go structs with placeholder values. See `data/twitch/examples/`.

```json
{
  "subscription": {
    "id": "12826",
    "status": "enabled",
    "type": "channel.hype_train.progress",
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
    "broadcaster_user_login": "examplestreamer",
    "broadcaster_user_name": "ExampleStreamer",
    "level": 100,
    "total": 100,
    "progress": 100,
    "goal": 100,
    "top_contributions": [
      {
        "total": 100,
        "type": "example",
        "user_id": "12826",
        "user_name": "ExampleStreamer",
        "user_login": "examplestreamer"
      }
    ],
    "last_contribution": {
      "total": 100,
      "type": "example",
      "user_id": "12826",
      "user_name": "ExampleStreamer",
      "user_login": "examplestreamer"
    },
    "started_at": "2026-12-15T00:00:00.000000000Z",
    "expires_at": "2026-12-15T00:00:00.000000000Z",
    "ended_at": "2026-12-15T00:00:00.000000000Z",
    "cooldown_ends_at": "2026-12-15T00:00:00.000000000Z"
  }
}
```

## Related

- [Manage EventSub subscriptions](../../endpoints/twitch/eventsub-subscriptions.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
- [Answer the Twitch verification challenge](../../guides/handle-twitch-challenge.md)
- [Helix `/helix/hypetrain/events`](../../endpoints/twitch/helix-hypetrain.md)
