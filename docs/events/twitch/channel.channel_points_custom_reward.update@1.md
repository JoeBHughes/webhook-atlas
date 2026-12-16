---
id: twitch.event.channel.channel_points_custom_reward.update@1
title: channel.channel_points_custom_reward.update (version 1)
doc_type: event
platform: twitch
audience:
  - partner-engineer
api_version: "1"
lifecycle: current
owner: docs-platform
last_verified: 2026-12-16
generated: true
source: "https://github.com/twitchdev/twitch-cli/tree/fd7dac646eea56c9ac9c1d36893e611de855c21e/internal/events/types/channel_points_reward"
related:
  - twitch.endpoints.eventsub.subscriptions
  - guide.verify-webhook-signatures
  - guide.handle-twitch-challenge
  - concept.webhook-envelopes
summary: Twitch EventSub subscription type channel.channel_points_custom_reward.update, version 1.
---

# channel.channel_points_custom_reward.update (version 1)

Twitch sends this EventSub notification to subscriptions of type `channel.channel_points_custom_reward.update`, version `1`. The payload shape comes from the `RewardEventSubEvent` struct in the official Twitch CLI, since Twitch publishes no machine-readable EventSub schema.

## Payload: `event`

| Field | Type | Required | Description |
|---|---|---|---|
| `event.id` | string | Yes |  |
| `event.broadcaster_user_id` | string | Yes |  |
| `event.broadcaster_user_login` | string | Yes |  |
| `event.broadcaster_user_name` | string | Yes |  |
| `event.is_enabled` | boolean | Yes |  |
| `event.is_paused` | boolean | Yes |  |
| `event.is_in_stock` | boolean | Yes |  |
| `event.title` | string | Yes |  |
| `event.cost` | integer | Yes |  |
| `event.prompt` | string | Yes |  |
| `event.is_user_input_required` | boolean | Yes |  |
| `event.should_redemptions_skip_request_queue` | boolean | Yes |  |
| `event.cooldown_expires_at` | string | Yes |  |
| `event.redemptions_redeemed_current_stream` | integer | Yes |  |
| `event.max_per_stream` | RewardMax | Yes |  |
| `event.max_per_stream.is_enabled` | boolean | Yes |  |
| `event.max_per_stream.value` | integer | Yes |  |
| `event.max_per_user_per_stream` | RewardMax | Yes |  |
| `event.max_per_user_per_stream.is_enabled` | boolean | Yes |  |
| `event.max_per_user_per_stream.value` | integer | Yes |  |
| `event.global_cooldown` | RewardGlobalCooldown | Yes |  |
| `event.global_cooldown.is_enabled` | boolean | Yes |  |
| `event.global_cooldown.seconds` | integer | Yes |  |
| `event.background_color` | string | Yes |  |
| `event.image` | RewardImage | Yes |  |
| `event.image.url_1x` | string | Yes |  |
| `event.image.url_2x` | string | Yes |  |
| `event.image.url_4x` | string | Yes |  |
| `event.default_image` | RewardImage | Yes |  |
| `event.default_image.url_1x` | string | Yes |  |
| `event.default_image.url_2x` | string | Yes |  |
| `event.default_image.url_4x` | string | Yes |  |

Field descriptions aren't in the CLI source. Check the Twitch EventSub reference for meanings.

## Example

Generated from the CLI's Go structs with placeholder values. See `data/twitch/examples/`.

```json
{
  "subscription": {
    "id": "12826",
    "status": "enabled",
    "type": "channel.channel_points_custom_reward.update",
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
    "is_enabled": false,
    "is_paused": false,
    "is_in_stock": false,
    "title": "Example title",
    "cost": 100,
    "prompt": "example",
    "is_user_input_required": false,
    "should_redemptions_skip_request_queue": false,
    "cooldown_expires_at": "2026-12-15T00:00:00.000000000Z",
    "redemptions_redeemed_current_stream": 100,
    "max_per_stream": {
      "is_enabled": false,
      "value": 100
    },
    "max_per_user_per_stream": {
      "is_enabled": false,
      "value": 100
    },
    "global_cooldown": {
      "is_enabled": false,
      "seconds": 100
    },
    "background_color": "example",
    "image": {
      "url_1x": "example",
      "url_2x": "example",
      "url_4x": "example"
    },
    "default_image": {
      "url_1x": "example",
      "url_2x": "example",
      "url_4x": "example"
    }
  }
}
```

## Related

- [Manage EventSub subscriptions](../../endpoints/twitch/eventsub-subscriptions.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
- [Answer the Twitch verification challenge](../../guides/handle-twitch-challenge.md)
- [Helix `/helix/channel_points/custom_rewards`](../../endpoints/twitch/helix-channel_points.md)
