---
id: mux.event.video.upload.asset_created
title: video.upload.asset_created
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
  - mux.endpoints.video.uploads
  - guide.verify-webhook-signatures
  - concept.webhook-envelopes
summary: Mux webhook event about an upload.
---

# video.upload.asset_created

Mux sends this event about an upload. The `data` field holds a `WebhookDirectUpload` object. The SDK type is `VideoUploadAssetCreatedWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `video.upload.asset_created` | Yes | Type for the webhook event |

## Payload: `data`

| Field | Type | Required | Description |
|---|---|---|---|
| `data.asset_id` | string | No | Only set once the upload is in the `asset_created` state. |
| `data.cors_origin` | string | Yes | If the upload URL will be used in a browser, you must specify the origin in order for the signed URL to have the correct CORS headers. |
| `data.id` | string | Yes | Unique identifier for the Direct Upload. |
| `data.new_asset_settings` | NewAssetSettings | No |  |
| `data.new_asset_settings.advanced_playback_policies` | array of AdvancedPlaybackPolicy | No | An array of playback policy objects that you want applied to this asset and available through `playback_ids`. `advanced_playback_policies` must be used instead of `playback_policies` when creating a DRM playback ID. |
| `data.new_asset_settings.copy_overlays` | boolean | No | If the created asset is a clip, this controls whether overlays are copied from the source asset. |
| `data.new_asset_settings.directives` | array of Directive | No | An array of Mux Robots directives to apply to the asset. |
| `data.new_asset_settings.encoding_tier` | `smart` or `baseline` or `premium` | No |  |
| `data.new_asset_settings.generate_shots` | boolean | No | Whether to perform shot detection on this asset. Shots are only generated for video assets and will not be generated for audio-only assets. |
| `data.new_asset_settings.inputs` | array of Input | No | An array of objects that each describe an input file to be used to create the asset. As a shortcut, input can also be a string URL for a file when only one input file is used. See `input[].url` for requirements. |
| `data.new_asset_settings.master_access` | `none` or `temporary` | No | Specify what level (if any) of support for master access. Master access can be enabled temporarily for your asset to be downloaded. See the [Download your videos guide](https://docs.mux.com/guides/enable-static-mp4-renditions) for more information. |
| `data.new_asset_settings.max_resolution_tier` | `1080p` or `1440p` or `2160p` | No | Max resolution tier can be used to control the maximum `resolution_tier` your asset is encoded, stored, and streamed at. If not set, this defaults to `1080p`. |
| `data.new_asset_settings.meta` | Meta | No | Customer provided metadata about this asset.  Note: This metadata may be publicly available via the video player. Do not include PII or sensitive information. |
| `data.new_asset_settings.mp4_support` | `none` or `standard` or `capped-1080p` or `audio-only` or `audio-only,capped-1080p` | No |  |
| `data.new_asset_settings.normalize_audio` | boolean | No | Normalize the audio track loudness level. This parameter is only applicable to on-demand (not live) assets. |
| `data.new_asset_settings.passthrough` | string | No | You can set this field to anything you want. It will be included in the asset details and related webhooks. If you're looking for more structured metadata, such as `title` or `external_id`, you can use the `meta` object instead. **Max: 255 characters**. |
| `data.new_asset_settings.playback_policies` | array of `public` or `signed` or `drm` | No | An array of playback policy names that you want applied to this asset and available through `playback_ids`. Options include:  - `"public"` (anyone with the playback URL can stream the asset). - `"signed"` (an additional access token is required to play the asset).  If no `playback_policies` are set, the asset will have no playback IDs and will therefore not be playable. For simplicity, a single string name can be used in place of the array in the case of only one playback policy. |
| `data.new_asset_settings.static_renditions` | array of StaticRendition | No | An array of static renditions to create for this asset. You may not enable both `static_renditions` and the deprecated `mp4_support`. |
| `data.new_asset_settings.test` | boolean | No | Marks the asset as a test asset when the value is set to true. A Test asset can help evaluate the Mux Video APIs without incurring any cost. There is no limit on number of test assets created. Test asset are watermarked with the Mux logo, limited to 10 seconds, deleted after 24 hrs. |
| `data.new_asset_settings.video_quality` | `basic` or `plus` or `premium` | No | The video quality controls the cost, quality, and available platform features for the asset. The default video quality for an account can be set in the Mux Dashboard. This field replaces the deprecated `encoding_tier` value. [See the video quality guide for more details.](https://docs.mux.com/guides/use-video-quality-levels) |
| `data.status` | `waiting` or `asset_created` or `errored` or `cancelled` or `timed_out` | Yes |  |
| `data.test` | boolean | No | Indicates if this is a test Direct Upload, in which case the Asset that gets created will be a `test` Asset. |
| `data.timeout` | number | Yes | Max time in seconds for the signed upload URL to be valid. If a successful upload has not occurred before the timeout limit, the direct upload is marked `timed_out` |
| `data.url` | string | No | The URL to upload the associated source media to. |

## Example

This example is the payload the Mux CLI sends for `mux webhooks trigger`, with fixed IDs. See `data/mux/examples/`.

```json
{
  "type": "video.upload.asset_created",
  "id": "34e9463a-0000-4000-8000-000000000000",
  "created_at": "2026-12-15T00:00:00.000000Z",
  "object": {
    "type": "upload",
    "id": "241b6ddce4ed655b57d85e"
  },
  "environment": {
    "name": "Development",
    "id": "env-example"
  },
  "data": {
    "id": "241b6ddce4ed655b57d85e",
    "status": "asset_created",
    "created_at": 1797292800,
    "timeout": 3600,
    "new_asset_settings": {
      "playback_policies": [
        "public"
      ]
    },
    "cors_origin": "https://example.com",
    "asset_id": "b43869c690c7cce6d87248"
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
| undeclared_field | `request_id` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `accessor` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `accessor_source` | The example sends this field, but the SDK type doesn't declare it. |

## Related

- [video/uploads endpoints](../../endpoints/mux/video-uploads.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
