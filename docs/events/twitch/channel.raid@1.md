---
id: twitch.event.channel.raid@1
title: channel.raid (version 1)
doc_type: event
platform: twitch
audience:
  - partner-engineer
api_version: "1"
lifecycle: current
owner: docs-platform
last_verified: 2026-12-16
generated: true
source: "https://github.com/twitchdev/twitch-cli/tree/fd7dac646eea56c9ac9c1d36893e611de855c21e/internal/events/types/raid"
related:
  - twitch.endpoints.eventsub.subscriptions
  - guide.verify-webhook-signatures
  - guide.handle-twitch-challenge
  - concept.webhook-envelopes
summary: Twitch EventSub subscription type channel.raid, version 1.
---

# channel.raid (version 1)

Twitch sends this EventSub notification to subscriptions of type `channel.raid`, version `1`. The payload shape comes from the `RaidEvent` struct in the official Twitch CLI, since Twitch publishes no machine-readable EventSub schema.

## Payload: `event`

| Field | Type | Required | Description |
|---|---|---|---|
| `event.to_broadcaster_user_id` | string | Yes |  |
| `event.to_broadcaster_user_login` | string | Yes |  |
| `event.to_broadcaster_user_name` | string | Yes |  |
| `event.from_broadcaster_user_id` | string | Yes |  |
| `event.from_broadcaster_user_login` | string | Yes |  |
| `event.from_broadcaster_user_name` | string | Yes |  |
| `event.viewers` | integer | Yes |  |

Field descriptions aren't in the CLI source. Check the Twitch EventSub reference for meanings.

## Example

Generated from the CLI's Go structs with placeholder values. See `data/twitch/examples/`.

```json
{
  "subscription": {
    "id": "12826",
    "status": "enabled",
    "type": "channel.raid",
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
    "to_broadcaster_user_id": "12826",
    "to_broadcaster_user_login": "examplestreamer",
    "to_broadcaster_user_name": "ExampleStreamer",
    "from_broadcaster_user_id": "12826",
    "from_broadcaster_user_login": "examplestreamer",
    "from_broadcaster_user_name": "ExampleStreamer",
    "viewers": 100
  }
}
```

## Related

- [Manage EventSub subscriptions](../../endpoints/twitch/eventsub-subscriptions.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
- [Answer the Twitch verification challenge](../../guides/handle-twitch-challenge.md)
- [Helix `/helix/raids`](../../endpoints/twitch/helix-raids.md)
