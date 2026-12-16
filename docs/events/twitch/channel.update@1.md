---
id: twitch.event.channel.update@1
title: channel.update (version 1)
doc_type: event
platform: twitch
audience:
  - partner-engineer
api_version: "1"
lifecycle: current
owner: docs-platform
last_verified: 2026-12-16
generated: true
source: "https://github.com/twitchdev/twitch-cli/tree/fd7dac646eea56c9ac9c1d36893e611de855c21e/internal/events/types/channel_update_v1"
related:
  - twitch.endpoints.eventsub.subscriptions
  - guide.verify-webhook-signatures
  - guide.handle-twitch-challenge
  - concept.webhook-envelopes
summary: Twitch EventSub subscription type channel.update, version 1.
---

# channel.update (version 1)

Twitch sends this EventSub notification to subscriptions of type `channel.update`, version `1`. The payload shape comes from the `ChannelUpdateEventSubEvent` struct in the official Twitch CLI, since Twitch publishes no machine-readable EventSub schema.

## Payload: `event`

| Field | Type | Required | Description |
|---|---|---|---|
| `event.broadcaster_user_id` | string | Yes |  |
| `event.broadcaster_user_login` | string | Yes |  |
| `event.broadcaster_user_name` | string | Yes |  |
| `event.title` | string | Yes |  |
| `event.language` | string | Yes |  |
| `event.category_id` | string | Yes |  |
| `event.category_name` | string | Yes |  |
| `event.is_mature` | boolean or null | No |  |
| `event.content_classification_labels` | array of string | No |  |

Field descriptions aren't in the CLI source. Check the Twitch EventSub reference for meanings.

## Example

Generated from the CLI's Go structs with placeholder values. See `data/twitch/examples/`.

```json
{
  "subscription": {
    "id": "12826",
    "status": "enabled",
    "type": "channel.update",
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
    "broadcaster_user_id": "12826",
    "broadcaster_user_login": "examplestreamer",
    "broadcaster_user_name": "ExampleStreamer",
    "title": "Example title",
    "language": "example",
    "category_id": "12826",
    "category_name": "ExampleStreamer",
    "is_mature": false,
    "content_classification_labels": [
      "example"
    ]
  }
}
```

## Related

- [Manage EventSub subscriptions](../../endpoints/twitch/eventsub-subscriptions.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
- [Answer the Twitch verification challenge](../../guides/handle-twitch-challenge.md)
- [Helix `/helix/channels`](../../endpoints/twitch/helix-channels.md)
