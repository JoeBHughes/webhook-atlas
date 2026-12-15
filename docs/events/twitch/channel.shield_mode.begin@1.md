---
id: twitch.event.channel.shield_mode.begin@1
title: channel.shield_mode.begin (version 1)
doc_type: event
platform: twitch
audience:
  - partner-engineer
api_version: "1"
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: true
source: "https://github.com/twitchdev/twitch-cli/tree/fd7dac646eea56c9ac9c1d36893e611de855c21e/internal/events/types/shield_mode"
related:
  - twitch.endpoints.eventsub.subscriptions
  - guide.verify-webhook-signatures
  - guide.handle-twitch-challenge
  - concept.webhook-envelopes
summary: Twitch EventSub subscription type channel.shield_mode.begin, version 1.
---

# channel.shield_mode.begin (version 1)

Twitch sends this EventSub notification to subscriptions of type `channel.shield_mode.begin`, version `1`. The payload shape comes from the `ShieldModeEventSubEvent` struct in the official Twitch CLI, since Twitch publishes no machine-readable EventSub schema.

This type uses its own envelope, `ShieldModeEventSubResponse`, instead of the usual `subscription` and `event` pair.

## Payload: `event`

| Field | Type | Required | Description |
|---|---|---|---|
| `event.broadcaster_user_id` | string | Yes |  |
| `event.broadcaster_user_name` | string | Yes |  |
| `event.broadcaster_user_login` | string | Yes |  |
| `event.moderator_user_id` | string | Yes |  |
| `event.moderator_user_name` | string | Yes |  |
| `event.moderator_user_login` | string | Yes |  |
| `event.started_at` | string | No |  |
| `event.ended_at` | string | No |  |

Field descriptions aren't in the CLI source. Check the Twitch EventSub reference for meanings.

## Example

Generated from the CLI's Go structs with placeholder values. See `data/twitch/examples/`.

```json
{
  "subscription": {
    "id": "12826",
    "status": "enabled",
    "type": "channel.shield_mode.begin",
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
    "broadcaster_user_name": "ExampleStreamer",
    "broadcaster_user_login": "examplestreamer",
    "moderator_user_id": "12826",
    "moderator_user_name": "ExampleStreamer",
    "moderator_user_login": "examplestreamer",
    "started_at": "2026-12-15T00:00:00.000000000Z",
    "ended_at": "2026-12-15T00:00:00.000000000Z"
  }
}
```

## Related

- [Manage EventSub subscriptions](../../endpoints/twitch/eventsub-subscriptions.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
- [Answer the Twitch verification challenge](../../guides/handle-twitch-challenge.md)
- [Helix `/helix/moderation/shield_mode`](../../endpoints/twitch/helix-moderation.md)
