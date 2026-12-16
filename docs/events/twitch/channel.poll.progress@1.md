---
id: twitch.event.channel.poll.progress@1
title: channel.poll.progress (version 1)
doc_type: event
platform: twitch
audience:
  - partner-engineer
api_version: "1"
lifecycle: current
owner: docs-platform
last_verified: 2026-12-16
generated: true
source: "https://github.com/twitchdev/twitch-cli/tree/fd7dac646eea56c9ac9c1d36893e611de855c21e/internal/events/types/poll"
related:
  - twitch.endpoints.eventsub.subscriptions
  - guide.verify-webhook-signatures
  - guide.handle-twitch-challenge
  - concept.webhook-envelopes
summary: Twitch EventSub subscription type channel.poll.progress, version 1.
---

# channel.poll.progress (version 1)

Twitch sends this EventSub notification to subscriptions of type `channel.poll.progress`, version `1`. The payload shape comes from the `PollEventSubEvent` struct in the official Twitch CLI, since Twitch publishes no machine-readable EventSub schema.

## Payload: `event`

| Field | Type | Required | Description |
|---|---|---|---|
| `event.id` | string | Yes |  |
| `event.broadcaster_user_id` | string | Yes |  |
| `event.broadcaster_user_login` | string | Yes |  |
| `event.broadcaster_user_name` | string | Yes |  |
| `event.title` | string | Yes |  |
| `event.choices` | array of PollEventSubEventChoice | Yes |  |
| `event.choices.id` | string | Yes |  |
| `event.choices.title` | string | Yes |  |
| `event.choices.bits_votes` | integer or null | No |  |
| `event.choices.channel_points_votes` | integer or null | No |  |
| `event.choices.votes` | integer or null | No |  |
| `event.bits_voting` | PollEventSubEventGoodVoting | Yes |  |
| `event.bits_voting.is_enabled` | boolean | Yes |  |
| `event.bits_voting.amount_per_vote` | integer | Yes |  |
| `event.channel_points_voting` | PollEventSubEventGoodVoting | Yes |  |
| `event.channel_points_voting.is_enabled` | boolean | Yes |  |
| `event.channel_points_voting.amount_per_vote` | integer | Yes |  |
| `event.status` | string | No |  |
| `event.started_at` | string | Yes |  |
| `event.ends_at` | string | No |  |
| `event.ended_at` | string | No |  |

Field descriptions aren't in the CLI source. Check the Twitch EventSub reference for meanings.

## Example

Generated from the CLI's Go structs with placeholder values. See `data/twitch/examples/`.

```json
{
  "subscription": {
    "id": "12826",
    "status": "enabled",
    "type": "channel.poll.progress",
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
    "choices": [
      {
        "id": "12826",
        "title": "Example title",
        "bits_votes": 100,
        "channel_points_votes": 100,
        "votes": 100
      }
    ],
    "bits_voting": {
      "is_enabled": false,
      "amount_per_vote": 100
    },
    "channel_points_voting": {
      "is_enabled": false,
      "amount_per_vote": 100
    },
    "status": "example",
    "started_at": "2026-12-15T00:00:00.000000000Z",
    "ends_at": "2026-12-15T00:00:00.000000000Z",
    "ended_at": "2026-12-15T00:00:00.000000000Z"
  }
}
```

## Related

- [Manage EventSub subscriptions](../../endpoints/twitch/eventsub-subscriptions.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
- [Answer the Twitch verification challenge](../../guides/handle-twitch-challenge.md)
- [Helix `/helix/polls`](../../endpoints/twitch/helix-polls.md)
