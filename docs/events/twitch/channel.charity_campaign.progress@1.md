---
id: twitch.event.channel.charity_campaign.progress@1
title: channel.charity_campaign.progress (version 1)
doc_type: event
platform: twitch
audience:
  - partner-engineer
api_version: "1"
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: true
source: "https://github.com/twitchdev/twitch-cli/tree/fd7dac646eea56c9ac9c1d36893e611de855c21e/internal/events/types/charity"
related:
  - twitch.endpoints.eventsub.subscriptions
  - guide.verify-webhook-signatures
  - guide.handle-twitch-challenge
  - concept.webhook-envelopes
summary: Twitch EventSub subscription type channel.charity_campaign.progress, version 1.
---

# channel.charity_campaign.progress (version 1)

Twitch sends this EventSub notification to subscriptions of type `channel.charity_campaign.progress`, version `1`. The payload shape comes from the `CharityEventSubEvent` struct in the official Twitch CLI, since Twitch publishes no machine-readable EventSub schema.

## Payload: `event`

| Field | Type | Required | Description |
|---|---|---|---|
| `event.campaign_id` | string or null | No |  |
| `event.id` | string | No |  |
| `event.broadcaster_user_id` | string | Yes |  |
| `event.broadcaster_user_name` | string | Yes |  |
| `event.broadcaster_user_login` | string | Yes |  |
| `event.user_id` | string or null | No |  |
| `event.user_name` | string or null | No |  |
| `event.user_login` | string or null | No |  |
| `event.charity_name` | string | Yes |  |
| `event.charity_description` | string | No |  |
| `event.charity_logo` | string | Yes |  |
| `event.charity_website` | string | No |  |
| `event.amount` | CharityEventSubEventAmount or null | No |  |
| `event.current_amount` | CharityEventSubEventAmount or null | No |  |
| `event.target_amount` | CharityEventSubEventAmount or null | No |  |
| `event.started_at` | string or null | No |  |
| `event.stopped_at` | string or null | No |  |

Field descriptions aren't in the CLI source. Check the Twitch EventSub reference for meanings.

## Example

Generated from the CLI's Go structs with placeholder values. See `data/twitch/examples/`.

```json
{
  "subscription": {
    "id": "12826",
    "status": "enabled",
    "type": "channel.charity_campaign.progress",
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
    "campaign_id": "12826",
    "id": "12826",
    "broadcaster_user_id": "12826",
    "broadcaster_user_name": "ExampleStreamer",
    "broadcaster_user_login": "examplestreamer",
    "user_id": "12826",
    "user_name": "ExampleStreamer",
    "user_login": "examplestreamer",
    "charity_name": "ExampleStreamer",
    "charity_description": "example",
    "charity_logo": "example",
    "charity_website": "example",
    "amount": {
      "value": 100,
      "decimal_places": 100,
      "currency": "example"
    },
    "current_amount": {
      "value": 100,
      "decimal_places": 100,
      "currency": "example"
    },
    "target_amount": {
      "value": 100,
      "decimal_places": 100,
      "currency": "example"
    },
    "started_at": "2026-12-15T00:00:00.000000000Z",
    "stopped_at": "2026-12-15T00:00:00.000000000Z"
  }
}
```

## Related

- [Manage EventSub subscriptions](../../endpoints/twitch/eventsub-subscriptions.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
- [Answer the Twitch verification challenge](../../guides/handle-twitch-challenge.md)
- [Helix `/helix/charity/campaigns`](../../endpoints/twitch/helix-charity.md)
- [Helix `/helix/charity/donations`](../../endpoints/twitch/helix-charity.md)
