---
id: twitch.event.channel.channel_points_custom_reward_redemption.update@1
title: channel.channel_points_custom_reward_redemption.update (version 1)
doc_type: event
platform: twitch
audience:
  - partner-engineer
api_version: "1"
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: true
source: "https://github.com/twitchdev/twitch-cli/tree/fd7dac646eea56c9ac9c1d36893e611de855c21e/internal/events/types/channel_points_redemption"
related:
  - twitch.endpoints.eventsub.subscriptions
  - guide.verify-webhook-signatures
  - guide.handle-twitch-challenge
  - concept.webhook-envelopes
summary: Twitch EventSub subscription type channel.channel_points_custom_reward_redemption.update, version 1.
---

# channel.channel_points_custom_reward_redemption.update (version 1)

Twitch sends this EventSub notification to subscriptions of type `channel.channel_points_custom_reward_redemption.update`, version `1`. The payload shape comes from the `RedemptionEventSubEvent` struct in the official Twitch CLI, since Twitch publishes no machine-readable EventSub schema.

## Payload: `event`

| Field | Type | Required | Description |
|---|---|---|---|
| `event.id` | string | Yes |  |
| `event.broadcaster_user_id` | string | Yes |  |
| `event.broadcaster_user_login` | string | Yes |  |
| `event.broadcaster_user_name` | string | Yes |  |
| `event.user_id` | string | Yes |  |
| `event.user_login` | string | Yes |  |
| `event.user_name` | string | Yes |  |
| `event.user_input` | string | Yes |  |
| `event.status` | string | Yes |  |
| `event.reward` | RedemptionReward | Yes |  |
| `event.reward.id` | string | Yes |  |
| `event.reward.title` | string | Yes |  |
| `event.reward.cost` | integer | Yes |  |
| `event.reward.prompt` | string | Yes |  |
| `event.redeemed_at` | string | Yes |  |

Field descriptions aren't in the CLI source. Check the Twitch EventSub reference for meanings.

## Example

Generated from the CLI's Go structs with placeholder values. See `data/twitch/examples/`.

```json
{
  "subscription": {
    "id": "12826",
    "status": "enabled",
    "type": "channel.channel_points_custom_reward_redemption.update",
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
    "user_id": "12826",
    "user_login": "examplestreamer",
    "user_name": "ExampleStreamer",
    "user_input": "example",
    "status": "example",
    "reward": {
      "id": "12826",
      "title": "Example title",
      "cost": 100,
      "prompt": "example"
    },
    "redeemed_at": "2026-12-15T00:00:00.000000000Z"
  }
}
```

## Related

- [Manage EventSub subscriptions](../../endpoints/twitch/eventsub-subscriptions.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
- [Answer the Twitch verification challenge](../../guides/handle-twitch-challenge.md)
- [Helix `/helix/channel_points/custom_rewards/redemptions`](../../endpoints/twitch/helix-channel_points.md)
