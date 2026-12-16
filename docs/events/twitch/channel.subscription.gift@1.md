---
id: twitch.event.channel.subscription.gift@1
title: channel.subscription.gift (version 1)
doc_type: event
platform: twitch
audience:
  - partner-engineer
api_version: "1"
lifecycle: current
owner: docs-platform
last_verified: 2026-12-16
generated: true
source: "https://github.com/twitchdev/twitch-cli/tree/fd7dac646eea56c9ac9c1d36893e611de855c21e/internal/events/types/gift"
related:
  - twitch.endpoints.eventsub.subscriptions
  - guide.verify-webhook-signatures
  - guide.handle-twitch-challenge
  - concept.webhook-envelopes
summary: Twitch EventSub subscription type channel.subscription.gift, version 1.
---

# channel.subscription.gift (version 1)

Twitch sends this EventSub notification to subscriptions of type `channel.subscription.gift`, version `1`. The payload shape comes from the `GiftEventSubEvent` struct in the official Twitch CLI, since Twitch publishes no machine-readable EventSub schema.

## Payload: `event`

| Field | Type | Required | Description |
|---|---|---|---|
| `event.user_id` | string | Yes |  |
| `event.user_login` | string | Yes |  |
| `event.user_name` | string | Yes |  |
| `event.broadcaster_user_id` | string | Yes |  |
| `event.broadcaster_user_login` | string | Yes |  |
| `event.broadcaster_user_name` | string | Yes |  |
| `event.tier` | string | Yes |  |
| `event.total` | integer | Yes |  |
| `event.is_anonymous` | boolean | Yes |  |
| `event.cumulative_total` | integer or null | No |  |

Field descriptions aren't in the CLI source. Check the Twitch EventSub reference for meanings.

## Example

Generated from the CLI's Go structs with placeholder values. See `data/twitch/examples/`.

```json
{
  "subscription": {
    "id": "12826",
    "status": "enabled",
    "type": "channel.subscription.gift",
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
    "user_id": "12826",
    "user_login": "examplestreamer",
    "user_name": "ExampleStreamer",
    "broadcaster_user_id": "12826",
    "broadcaster_user_login": "examplestreamer",
    "broadcaster_user_name": "ExampleStreamer",
    "tier": "example",
    "total": 100,
    "is_anonymous": false,
    "cumulative_total": 100
  }
}
```

## Related

- [Manage EventSub subscriptions](../../endpoints/twitch/eventsub-subscriptions.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
- [Answer the Twitch verification challenge](../../guides/handle-twitch-challenge.md)
- [Helix `/helix/subscriptions`](../../endpoints/twitch/helix-subscriptions.md)
