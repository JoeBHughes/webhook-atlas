---
id: twitch.event.drop.entitlement.grant@1
title: drop.entitlement.grant (version 1)
doc_type: event
platform: twitch
audience:
  - partner-engineer
api_version: "1"
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: true
source: "https://github.com/twitchdev/twitch-cli/tree/fd7dac646eea56c9ac9c1d36893e611de855c21e/internal/events/types/drop"
related:
  - twitch.endpoints.eventsub.subscriptions
  - guide.verify-webhook-signatures
  - guide.handle-twitch-challenge
  - concept.webhook-envelopes
summary: Twitch EventSub subscription type drop.entitlement.grant, version 1.
---

# drop.entitlement.grant (version 1)

Twitch sends this EventSub notification to subscriptions of type `drop.entitlement.grant`, version `1`. The payload shape comes from the `DropsEntitlementEventSubEvent` struct in the official Twitch CLI, since Twitch publishes no machine-readable EventSub schema.

This type uses its own envelope, `DropsEntitlementEventSubResponse`, instead of the usual `subscription` and `event` pair.

## Payload: `event`

| Field | Type | Required | Description |
|---|---|---|---|
| `event.id` | string | Yes |  |
| `event.data` | DropsEntitlementEventSubEventData | Yes |  |
| `event.data.entitlement_id` | string | Yes |  |
| `event.data.benefit_id` | string | Yes |  |
| `event.data.campaign_id` | string | Yes |  |
| `event.data.organization_id` | string | Yes |  |
| `event.data.created_at` | string | Yes |  |
| `event.data.user_id` | string | Yes |  |
| `event.data.user_name` | string | Yes |  |
| `event.data.user_login` | string | Yes |  |
| `event.data.category_id` | string | Yes |  |
| `event.data.category_name` | string | Yes |  |

Field descriptions aren't in the CLI source. Check the Twitch EventSub reference for meanings.

## Example

Generated from the CLI's Go structs with placeholder values. See `data/twitch/examples/`.

```json
{
  "subscription": {
    "id": "12826",
    "status": "enabled",
    "type": "drop.entitlement.grant",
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
  "events": [
    {
      "id": "12826",
      "data": {
        "entitlement_id": "12826",
        "benefit_id": "12826",
        "campaign_id": "12826",
        "organization_id": "12826",
        "created_at": "2026-12-15T00:00:00.000000000Z",
        "user_id": "12826",
        "user_name": "ExampleStreamer",
        "user_login": "examplestreamer",
        "category_id": "12826",
        "category_name": "ExampleStreamer"
      }
    }
  ]
}
```

## Related

- [Manage EventSub subscriptions](../../endpoints/twitch/eventsub-subscriptions.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
- [Answer the Twitch verification challenge](../../guides/handle-twitch-challenge.md)
- [Helix `/helix/entitlements/drops`](../../endpoints/twitch/helix-entitlements.md)
