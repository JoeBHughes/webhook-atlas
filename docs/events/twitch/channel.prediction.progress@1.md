---
id: twitch.event.channel.prediction.progress@1
title: channel.prediction.progress (version 1)
doc_type: event
platform: twitch
audience:
  - partner-engineer
api_version: "1"
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: true
source: "https://github.com/twitchdev/twitch-cli/tree/fd7dac646eea56c9ac9c1d36893e611de855c21e/internal/events/types/prediction"
related:
  - twitch.endpoints.eventsub.subscriptions
  - guide.verify-webhook-signatures
  - guide.handle-twitch-challenge
  - concept.webhook-envelopes
summary: Twitch EventSub subscription type channel.prediction.progress, version 1.
---

# channel.prediction.progress (version 1)

Twitch sends this EventSub notification to subscriptions of type `channel.prediction.progress`, version `1`. The payload shape comes from the `PredictionEventSubEvent` struct in the official Twitch CLI, since Twitch publishes no machine-readable EventSub schema.

## Payload: `event`

| Field | Type | Required | Description |
|---|---|---|---|
| `event.id` | string | Yes |  |
| `event.broadcaster_user_id` | string | Yes |  |
| `event.broadcaster_user_login` | string | Yes |  |
| `event.broadcaster_user_name` | string | Yes |  |
| `event.title` | string | Yes |  |
| `event.winning_outcome_id` | string | No |  |
| `event.outcomes` | array of PredictionEventSubEventOutcomes | Yes |  |
| `event.outcomes.id` | string | Yes |  |
| `event.outcomes.title` | string | Yes |  |
| `event.outcomes.color` | string | Yes |  |
| `event.outcomes.users` | integer or null | No |  |
| `event.outcomes.channel_points` | integer or null | No |  |
| `event.outcomes.top_predictors` | array of PredictionEventSubEventTopPredictors or null | No |  |
| `event.started_at` | string | Yes |  |
| `event.locks_at` | string | No |  |
| `event.locked_at` | string | No |  |
| `event.ended_at` | string | No |  |
| `event.status` | string | No |  |

Field descriptions aren't in the CLI source. Check the Twitch EventSub reference for meanings.

## Example

Generated from the CLI's Go structs with placeholder values. See `data/twitch/examples/`.

```json
{
  "subscription": {
    "id": "12826",
    "status": "enabled",
    "type": "channel.prediction.progress",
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
    "title": "Example title",
    "winning_outcome_id": "12826",
    "outcomes": [
      {
        "id": "12826",
        "title": "Example title",
        "color": "example",
        "users": 100,
        "channel_points": 100,
        "top_predictors": [
          {
            "user_id": "12826",
            "user_login": "examplestreamer",
            "user_name": "ExampleStreamer",
            "channel_points_won": 100,
            "channel_points_used": 100
          }
        ]
      }
    ],
    "started_at": "2026-12-15T00:00:00.000000000Z",
    "locks_at": "2026-12-15T00:00:00.000000000Z",
    "locked_at": "2026-12-15T00:00:00.000000000Z",
    "ended_at": "2026-12-15T00:00:00.000000000Z",
    "status": "example"
  }
}
```

## Related

- [Manage EventSub subscriptions](../../endpoints/twitch/eventsub-subscriptions.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
- [Answer the Twitch verification challenge](../../guides/handle-twitch-challenge.md)
- [Helix `/helix/predictions`](../../endpoints/twitch/helix-predictions.md)
