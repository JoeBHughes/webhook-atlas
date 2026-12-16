---
id: mux.event.video.delivery.high_traffic
title: video.delivery.high_traffic
doc_type: event
platform: mux
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-16
generated: true
source: "https://github.com/muxinc/mux-node-sdk/blob/608582f35084f9d597dc40ea9d8ec27ef1e6e320/src/resources/webhooks/webhooks.ts"
related:
  - mux.endpoints.video.delivery-usage
  - guide.verify-webhook-signatures
  - concept.webhook-envelopes
summary: Mux webhook event about a delivery.
---

# video.delivery.high_traffic

Mux sends this event about a delivery. The `data` field holds a `WebhookVideoDeliveryHighTraffic` object. The SDK type is `VideoDeliveryHighTrafficWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `video.delivery.high_traffic` | Yes | Type for the webhook event |

## Payload: `data`

| Field | Type | Required | Description |
|---|---|---|---|
| `data.data` | array of Data | No |  |
| `data.data.asset_duration` | number | Yes | The duration of the asset in seconds. |
| `data.data.asset_encoding_tier` | `smart` or `baseline` or `premium` | Yes |  |
| `data.data.asset_id` | string | Yes | Unique identifier for the asset. |
| `data.data.asset_resolution_tier` | `audio-only` or `720p` or `1080p` or `1440p` or `2160p` | Yes | The resolution tier that the asset was ingested at, affecting billing for ingest & storage |
| `data.data.asset_state` | `ready` or `errored` or `deleted` | Yes | The state of the asset. |
| `data.data.asset_video_quality` | `basic` or `plus` or `premium` | No | The video quality that the asset was ingested at. This field replaces `asset_encoding_tier`. [See the video quality guide for more details.](https://docs.mux.com/guides/use-video-quality-levels) |
| `data.data.created_at` | number | Yes | Time at which the asset was created. Measured in seconds since the Unix epoch. |
| `data.data.deleted_at` | number | No | If exists, time at which the asset was deleted. Measured in seconds since the Unix epoch. |
| `data.data.delivered_seconds` | number | Yes | Total number of delivered seconds during this time window. |
| `data.data.delivered_seconds_by_resolution` | DeliveredSecondsByResolution | Yes | Seconds delivered broken into resolution tiers. Each tier will only be displayed if there was content delivered in the tier. |
| `data.data.live_stream_id` | string | No | Unique identifier for the live stream that created the asset. |
| `data.data.passthrough` | string | No | The `passthrough` value for the asset. |
| `data.id` | string | No |  |
| `data.threshold` | number | No | Current threshold set for alerting |
| `data.timeframe` | array of number | No |  |

## Example

The Mux CLI can't send this event type, so there's no tested example. See [Contract check results](../../reference/contract-findings.md).


## Related

- [video/delivery-usage endpoints](../../endpoints/mux/video-delivery-usage.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
