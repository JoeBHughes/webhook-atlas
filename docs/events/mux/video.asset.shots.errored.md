---
id: mux.event.video.asset.shots.errored
title: video.asset.shots.errored
doc_type: event
platform: mux
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: true
source: "https://github.com/muxinc/mux-node-sdk/blob/608582f35084f9d597dc40ea9d8ec27ef1e6e320/src/resources/webhooks/webhooks.ts"
related:
  - mux.endpoints.video.assets
  - guide.verify-webhook-signatures
  - concept.webhook-envelopes
summary: Mux webhook event about an asset.
---

# video.asset.shots.errored

Mux sends this event about an asset. The `data` field holds a `VideoAssetShotsErroredWebhookEvent.Data` object. The SDK type is `VideoAssetShotsErroredWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `video.asset.shots.errored` | Yes | Type for the webhook event |

## Payload: `data`

| Field | Type | Required | Description |
|---|---|---|---|
| `data.asset_id` | string | No | Unique identifier for the Asset. Max 255 characters. |
| `data.created_at` | number | Yes |  |
| `data.errors` | Errors | No | An object describing any errors encountered during the shot detection process. This field is only present when `status` is `errored`. |
| `data.errors.messages` | array of string | No | A list of error messages describing the errors that occurred in more detail |
| `data.errors.type` | string | No | The type of error that occurred |
| `data.shots_manifest_url` | string | No | A URL to a JSON manifest describing the shot changes detected in the video along with shot preview images for each shot. This field is only present when `status` is `completed`. |
| `data.status` | `pending` or `completed` or `errored` or `skipped` or `deleted` | Yes | The status of the shot detection process |

## Example

The Mux CLI can't send this event type, so there's no tested example. See [Contract check results](../../reference/contract-findings.md).


## Related

- [video/assets endpoints](../../endpoints/mux/video-assets.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
