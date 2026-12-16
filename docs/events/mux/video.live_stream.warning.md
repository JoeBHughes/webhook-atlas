---
id: mux.event.video.live_stream.warning
title: video.live_stream.warning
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
  - mux.endpoints.video.live-streams
  - guide.verify-webhook-signatures
  - concept.webhook-envelopes
summary: Mux webhook event about a live stream.
---

# video.live_stream.warning

Mux sends this event about a live stream. The `data` field holds a `WebhookLiveStreamWarning` object. The SDK type is `VideoLiveStreamWarningWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `video.live_stream.warning` | Yes | Type for the webhook event |

## Payload: `data`

| Field | Type | Required | Description |
|---|---|---|---|
| `data.active_asset_id` | string | No | The Asset that is currently being created if there is an active broadcast. |
| `data.id` | string | No | Unique identifier for the Live Stream. Max 255 characters. |
| `data.passthrough` | string | No | Arbitrary user-supplied metadata set for the asset. Max 255 characters. |
| `data.status` | `active` or `idle` or `disabled` | No | `idle` indicates that there is no active broadcast. `active` indicates that there is an active broadcast and `disabled` status indicates that no future RTMP streams can be published. |
| `data.stream_key` | string | No | Unique key used for streaming to a Mux RTMP endpoint. This should be considered as sensitive as credentials, anyone with this stream key can begin streaming. Max 64 characters. |
| `data.warning` | Warning | No |  |
| `data.warning.message` | string | No | Human-readable detail for the warning. |
| `data.warning.type` | string | No | Short identifier for the warning, e.g. `custom_slate_unavailable`, `custom_slate_invalid`, `custom_slate_error`, `embedded_subtitles_unsupported`. New values may be added. |

## Example

This example is the payload the Mux CLI sends for `mux webhooks trigger`, with fixed IDs. See `data/mux/examples/`.

```json
{
  "type": "video.live_stream.warning",
  "id": "e854dbac-0000-4000-8000-000000000000",
  "created_at": "2026-12-15T00:00:00.000000Z",
  "object": {
    "type": "live-stream",
    "id": "a14798aeb6e1cd695c1e05"
  },
  "environment": {
    "name": "Development",
    "id": "env-example"
  },
  "data": {
    "id": "a14798aeb6e1cd695c1e05",
    "status": "idle",
    "created_at": 1797292800,
    "stream_key": "081fdb138d9862a64f7c78",
    "playback_ids": [
      {
        "id": "a13775111bc7ccf81818d7",
        "policy": "public"
      }
    ],
    "new_asset_settings": {
      "playback_policies": [
        "public"
      ]
    },
    "latency_mode": "low",
    "reconnect_window": 60,
    "max_continuous_duration": 43200
  },
  "request_id": null,
  "attempts": [],
  "accessor": null,
  "accessor_source": null
}
```

## Differences between official sources

The contract check found these differences between the platform's CLI example and its SDK type. See [Contract check results](../../reference/contract-findings.md).

| Kind | Field | Detail |
|---|---|---|
| undeclared_field | `data.created_at` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.playback_ids` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.new_asset_settings` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.latency_mode` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.reconnect_window` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.max_continuous_duration` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `request_id` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `accessor` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `accessor_source` | The example sends this field, but the SDK type doesn't declare it. |

## Related

- [video/live-streams endpoints](../../endpoints/mux/video-live-streams.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
