---
id: mux.event.video.asset.warning
title: video.asset.warning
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
  - mux.endpoints.video.assets
  - guide.verify-webhook-signatures
  - concept.webhook-envelopes
summary: Mux webhook event about an asset.
---

# video.asset.warning

Mux sends this event about an asset. The `data` field holds a `WebhookAssetWarning` object. The SDK type is `VideoAssetWarningWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `video.asset.warning` | Yes | Type for the webhook event |

## Payload: `data`

| Field | Type | Required | Description |
|---|---|---|---|
| `data.id` | string | No | Unique identifier for the Asset. Max 255 characters. |
| `data.live_stream_id` | string | No | Unique identifier for the live stream. This is an optional parameter added when the asset is created from a live stream. |
| `data.passthrough` | string | No | You can set this field to anything you want. It will be included in the asset details and related webhooks. If you're looking for more structured metadata, such as `title` or `external_id` , you can use the `meta` object instead. **Max: 255 characters**. |
| `data.source_asset_id` | string | No | Asset Identifier of the video used as the source for creating the clip. |
| `data.status` | `preparing` or `ready` or `errored` | No | The status of the asset. |
| `data.upload_id` | string | No | Unique identifier for the Direct Upload. This is an optional parameter added when the asset is created from a direct upload. |
| `data.warning` | Warning | No |  |
| `data.warning.message` | string | No | Human-readable detail for the warning. |
| `data.warning.type` | string | No | Short identifier for the warning, e.g. `custom_slate_unavailable`, `custom_slate_invalid`, `custom_slate_error`, `embedded_subtitles_unsupported`. New values may be added. |

## Example

This example is the payload the Mux CLI sends for `mux webhooks trigger`, with fixed IDs. See `data/mux/examples/`.

```json
{
  "type": "video.asset.warning",
  "id": "0f98b6c8-0000-4000-8000-000000000000",
  "created_at": "2026-12-15T00:00:00.000000Z",
  "object": {
    "type": "asset",
    "id": "685665f9aa3a74d7c75cf2"
  },
  "environment": {
    "name": "Development",
    "id": "env-example"
  },
  "data": {
    "id": "685665f9aa3a74d7c75cf2",
    "status": "ready",
    "created_at": 1797292800,
    "video_quality": "plus",
    "max_resolution_tier": "1080p",
    "encoding_tier": "smart",
    "ingest_type": "on_demand_url",
    "master_access": "none",
    "mp4_support": "none",
    "normalize_audio": false,
    "passthrough": "",
    "is_live": false,
    "test": false,
    "meta": {
      "title": "",
      "creator_id": "",
      "external_id": ""
    },
    "progress": {
      "state": "completed",
      "progress": 100
    },
    "duration": 120.5,
    "aspect_ratio": "16:9",
    "max_stored_resolution": "HD",
    "max_stored_frame_rate": 29.97,
    "resolution_tier": "1080p",
    "tracks": [
      {
        "type": "video",
        "id": "f2798e3bca135d03ecdae5",
        "status": "ready",
        "primary": true,
        "max_width": 1920,
        "max_height": 1080,
        "max_frame_rate": 29.97,
        "duration": 120.5
      },
      {
        "type": "audio",
        "id": "11182f9b71ecda505cd9d9",
        "status": "ready",
        "primary": true,
        "name": "Default",
        "language_code": "und",
        "max_channels": 2,
        "duration": 120.5
      }
    ],
    "playback_ids": [
      {
        "id": "ac5bf968706c47b30be02d",
        "policy": "public"
      }
    ],
    "static_renditions": {
      "status": "ready"
    }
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
| undeclared_field | `data.video_quality` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.max_resolution_tier` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.encoding_tier` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.ingest_type` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.master_access` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.mp4_support` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.normalize_audio` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.is_live` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.test` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.meta` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.progress` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.duration` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.aspect_ratio` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.max_stored_resolution` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.max_stored_frame_rate` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.resolution_tier` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.tracks` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.playback_ids` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `data.static_renditions` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `request_id` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `accessor` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `accessor_source` | The example sends this field, but the SDK type doesn't declare it. |

## Related

- [video/assets endpoints](../../endpoints/mux/video-assets.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
