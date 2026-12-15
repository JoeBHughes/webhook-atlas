---
id: twitch.event.channel.follow@2
title: channel.follow (version 2)
doc_type: event
platform: twitch
audience:
  - partner-engineer
api_version: "2"
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: true
source: "https://github.com/twitchdev/twitch-cli/tree/fd7dac646eea56c9ac9c1d36893e611de855c21e/internal/events/types/follow"
related:
  - twitch.endpoints.eventsub.subscriptions
  - guide.verify-webhook-signatures
  - guide.handle-twitch-challenge
  - concept.webhook-envelopes
summary: Twitch EventSub subscription type channel.follow, version 2.
---

# channel.follow (version 2)

Twitch sends this EventSub notification to subscriptions of type `channel.follow`, version `2`. The payload shape comes from the `FollowEventSubEvent` struct in the official Twitch CLI, since Twitch publishes no machine-readable EventSub schema.

## Payload: `event`

| Field | Type | Required | Description |
|---|---|---|---|
| `event.user_id` | string | Yes |  |
| `event.user_login` | string | Yes |  |
| `event.user_name` | string | Yes |  |
| `event.broadcaster_user_id` | string | Yes |  |
| `event.broadcaster_user_login` | string | Yes |  |
| `event.broadcaster_user_name` | string | Yes |  |
| `event.followed_at` | string | Yes |  |

Field descriptions aren't in the CLI source. Check the Twitch EventSub reference for meanings.

## Example

Generated from the CLI's Go structs with placeholder values. See `data/twitch/examples/`.

```json
{
  "subscription": {
    "id": "12826",
    "status": "enabled",
    "type": "channel.follow",
    "version": "2",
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
    "user_id": "12826",
    "user_login": "examplestreamer",
    "user_name": "ExampleStreamer",
    "broadcaster_user_id": "12826",
    "broadcaster_user_login": "examplestreamer",
    "broadcaster_user_name": "ExampleStreamer",
    "followed_at": "2026-12-15T00:00:00.000000000Z"
  }
}
```

## Related

- [Manage EventSub subscriptions](../../endpoints/twitch/eventsub-subscriptions.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
- [Answer the Twitch verification challenge](../../guides/handle-twitch-challenge.md)
- [Helix `/helix/channels/followers`](../../endpoints/twitch/helix-channels.md)
