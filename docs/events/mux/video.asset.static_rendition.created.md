---
id: mux.event.video.asset.static_rendition.created
title: video.asset.static_rendition.created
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
summary: Mux webhook event about a static rendition.
---

# video.asset.static_rendition.created

Mux sends this event about a static rendition. The `data` field holds a `WebhookAssetStaticRendition` object. The SDK type is `VideoAssetStaticRenditionCreatedWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `video.asset.static_rendition.created` | Yes | Type for the webhook event |

## Payload: `data`

| Field | Type | Required | Description |
|---|---|---|---|
| `data.asset_id` | string | No | Unique identifier for the Asset. Max 255 characters. |
| `data.bitrate` | number | No | The bitrate in bits per second |
| `data.error` | Error | No | Object that describes any errors that happened when processing this asset. |
| `data.error.messages` | array of string | No | Error messages with more details. |
| `data.error.type` | string | No | The type of error that occurred for this asset. |
| `data.ext` | `mp4` or `m4a` | No | Extension of the static rendition file |
| `data.filesize` | number | No | The file size in bytes |
| `data.height` | number | No | The height of the static rendition's file in pixels |
| `data.id` | string | No | The ID of this static rendition, used in managing this static rendition. Only present for static renditions created with the Static Renditions API. Not set for renditions created with the deprecated `mp4_support` option. |
| `data.name` | `low.mp4` or `medium.mp4` or `high.mp4` or `highest.mp4` or `audio.m4a` or `capped-1080p.mp4` or `2160p.mp4` or `1440p.mp4` … | No | Name of the static rendition file |
| `data.passthrough` | string | No | Arbitrary user-supplied metadata set for the static rendition. Max 255 characters. |
| `data.resolution` | `highest` or `audio-only` or `2160p` or `1440p` or `1080p` or `720p` or `540p` or `480p` … | No | Indicates the resolution of this specific MP4 version of this asset. Only present for static renditions created with the Static Renditions API. Not set for renditions created with the deprecated `mp4_support` option. |
| `data.resolution_tier` | `2160p` or `1440p` or `1080p` or `720p` or `audio-only` | No | Indicates the resolution tier of this specific MP4 version of this asset. Only present for static renditions created with the Static Renditions API. Not set for renditions created with the deprecated `mp4_support` option. |
| `data.status` | `ready` or `preparing` or `skipped` or `errored` or `deleted` | No | Indicates the status of this specific MP4 version of this asset. Only present for static renditions created with the Static Renditions API. Not set for renditions created with the deprecated `mp4_support` option. For `mp4_support` renditions, see the top-level `static_renditions.status` field on the asset instead.  - `ready` indicates the MP4 has been generated and is ready for download - `preparing` indicates the asset has not been ingested or the static rendition   is still being generated after an asset is ready - `skipped` indicates the static rendition will not be generated because the   requested resolution conflicts with the asset attributes after the asset has   been ingested - `errored` indicates the static rendition cannot be generated. For example, an   asset could not be ingested |
| `data.type` | `standard` or `advanced` | No | Indicates the static rendition type of this specific MP4 version of this asset. Only present for static renditions created with the Static Renditions API. Not set for renditions created with the deprecated `mp4_support` option. |
| `data.width` | number | No | The width of the static rendition's file in pixels |

## Example

This example is the payload the Mux CLI sends for `mux webhooks trigger`, with fixed IDs. See `data/mux/examples/`.

```json
{
  "type": "video.asset.static_rendition.created",
  "id": "4c023857-0000-4000-8000-000000000000",
  "created_at": "2026-12-15T00:00:00.000000Z",
  "object": {
    "type": "static-rendition",
    "id": "79d16c9523c0710bae90ea"
  },
  "environment": {
    "name": "Development",
    "id": "env-example"
  },
  "data": {
    "id": "79d16c9523c0710bae90ea",
    "name": "720p.mp4",
    "ext": "mp4",
    "resolution": "720p",
    "resolution_tier": "720p",
    "width": 1280,
    "height": 720,
    "bitrate": 2000000,
    "filesize": "30000000",
    "status": "preparing",
    "type": "standard"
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
| schema_error | `data/filesize` | '30000000' is not of type 'number' |
| undeclared_field | `request_id` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `accessor` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `accessor_source` | The example sends this field, but the SDK type doesn't declare it. |

## Related

- [video/assets endpoints](../../endpoints/mux/video-assets.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
