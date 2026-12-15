---
id: mux.event.video.asset.ready
title: video.asset.ready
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
  - guide.publish-when-asset-ready
summary: Mux webhook event about an asset.
---

# video.asset.ready

Mux sends this event about an asset. The `data` field holds a `WebhookAsset` object. The SDK type is `VideoAssetReadyWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `video.asset.ready` | Yes | Type for the webhook event |

## Payload: `data`

| Field | Type | Required | Description |
|---|---|---|---|
| `data.aspect_ratio` | string | No | The aspect ratio of the asset in the form of `width:height`, for example `16:9`. |
| `data.created_at` | number | Yes |  |
| `data.directives` | array of Directive | No | The Mux Robots directives applied to the asset. |
| `data.directives.id` | string | Yes | The Mux Robots directive identifier. |
| `data.duration` | number | No | The duration of the asset in seconds (max duration for a single asset is 12 hours). |
| `data.encoding_tier` | `smart` or `baseline` or `premium` | Yes |  |
| `data.errors` | Errors | No | Object that describes any errors that happened when processing this asset. |
| `data.errors.messages` | array of string | No | Error messages with more details. |
| `data.errors.type` | string | No | The type of error that occurred for this asset. |
| `data.generate_shots` | boolean | No | Whether to perform shot detection on this asset. Shots are only generated for video assets and will not be generated for audio-only assets. |
| `data.id` | string | Yes | Unique identifier for the Asset. Max 255 characters. |
| `data.ingest_type` | `on_demand_url` or `on_demand_direct_upload` or `on_demand_clip` or `live_rtmp` or `live_srt` | No | The type of ingest used to create the asset. |
| `data.is_live` | boolean | No | Indicates whether the live stream that created this asset is currently `active` and not in `idle` state. This is an optional parameter added when the asset is created from a live stream. |
| `data.live_stream_id` | string | No | Unique identifier for the live stream. This is an optional parameter added when the asset is created from a live stream. |
| `data.master` | Master | No | An object containing the current status of Master Access and the link to the Master MP4 file when ready. This object does not exist if `master_access` is set to `none` and when the temporary URL expires. |
| `data.master.status` | `ready` or `preparing` or `errored` | No |  |
| `data.master.url` | string | No | The temporary URL to the master version of the video, as an MP4 file. This URL will expire after 24 hours. |
| `data.master_access` | `temporary` or `none` | Yes |  |
| `data.max_resolution_tier` | `1080p` or `1440p` or `2160p` | Yes | Max resolution tier can be used to control the maximum `resolution_tier` your asset is encoded, stored, and streamed at. If not set, this defaults to `1080p`. |
| `data.max_stored_frame_rate` | number | No | The maximum frame rate that has been stored for the asset. The asset may be delivered at lower frame rates depending on the device and bandwidth, however it cannot be delivered at a higher value than is stored. This field may return -1 if the frame rate of the input cannot be reliably determined. |
| `data.max_stored_resolution` | `Audio only` or `SD` or `HD` or `FHD` or `UHD` | No |  |
| `data.meta` | Meta | No | Customer provided metadata about this asset.  Note: This metadata may be publicly available via the video player. Do not include PII or sensitive information. |
| `data.meta.creator_id` | string | No | This is an identifier you provide to keep track of the creator of the asset. Max 128 code points. |
| `data.meta.external_id` | string | No | This is an identifier you provide to link the asset to your own data. Max 128 code points. |
| `data.meta.title` | string | No | The asset title. Max 512 code points. |
| `data.mp4_support` | `standard` or `none` or `capped-1080p` or `audio-only` or `audio-only,capped-1080p` | No |  |
| `data.non_standard_input_reasons` | NonStandardInputReasons | No | An object containing one or more reasons the input file is non-standard. See [the guide on minimizing processing time](https://docs.mux.com/guides/minimize-processing-time) for more information on what a standard input is defined as. This object only exists on on-demand assets that have non-standard inputs, so if missing you can assume the input qualifies as standard. |
| `data.non_standard_input_reasons.audio_codec` | string | No | The audio codec used on the input file. Non-AAC audio codecs are non-standard. |
| `data.non_standard_input_reasons.audio_edit_list` | `non-standard` | No | Audio Edit List reason indicates that the input file's audio track contains a complex Edit Decision List. |
| `data.non_standard_input_reasons.pixel_aspect_ratio` | string | No | The video pixel aspect ratio of the input file. |
| `data.non_standard_input_reasons.unexpected_media_file_parameters` | `non-standard` | No | A catch-all reason when the input file in created with non-standard encoding parameters. |
| `data.non_standard_input_reasons.unexpected_video_parameters` | string | No |  |
| `data.non_standard_input_reasons.unsupported_pixel_format` | string | No | The video pixel format, as a string, returned by libav. Considered non-standard if not one of yuv420p or yuvj420p. HEVC inputs additionally permit yuv420p10le. |
| `data.non_standard_input_reasons.video_bitrate` | `high` | No | The video bitrate of the input file is `high`. This parameter is present when the average bitrate of any key frame interval (also known as Group of Pictures or GOP) is higher than what's considered standard which typically is 16 Mbps. |
| `data.non_standard_input_reasons.video_codec` | string | No | The video codec used on the input file. For example, the input file encoded with `av1` video codec is non-standard and the value of this parameter is `av1`. |
| `data.non_standard_input_reasons.video_edit_list` | `non-standard` | No | Video Edit List reason indicates that the input file's video track contains a complex Edit Decision List. |
| `data.non_standard_input_reasons.video_frame_rate` | string | No | The video frame rate of the input file. Video with average frames per second (fps) less than 5 or greater than 120 is non-standard. A `-1` frame rate value indicates Mux could not determine the frame rate of the video track. |
| `data.non_standard_input_reasons.video_gop_size` | `high` | No | The video key frame Interval (also called as Group of Picture or GOP) of the input file is `high`. This parameter is present when the gop is greater than 20 seconds. |
| `data.non_standard_input_reasons.video_resolution` | string | No | The video resolution of the input file. Video resolution higher than 2048 pixels on any one dimension (height or width) is considered non-standard, The resolution value is presented as `width` x `height` in pixels. |
| `data.normalize_audio` | boolean | No | Normalize the audio track loudness level. This parameter is only applicable to on-demand (not live) assets. |
| `data.passthrough` | string | No | You can set this field to anything you want. It will be included in the asset details and related webhooks. If you're looking for more structured metadata, such as `title` or `external_id` , you can use the `meta` object instead. **Max: 255 characters**. |
| `data.playback_ids` | array of PlaybackIds | No | An array of Playback ID objects. Use these to create HLS playback URLs. See [Play your videos](https://docs.mux.com/guides/play-your-videos) for more details. |
| `data.playback_ids.drm_configuration_id` | string | No | The DRM configuration used by this playback ID. Must only be set when `policy` is set to `drm`. |
| `data.playback_ids.id` | string | Yes | Unique identifier for the PlaybackID |
| `data.playback_ids.policy` | `public` or `signed` or `drm` | Yes | - `public` playback IDs are accessible by constructing an HLS URL like   `https://stream.mux.com/${PLAYBACK_ID}`  - `signed` playback IDs should be used with tokens   `https://stream.mux.com/${PLAYBACK_ID}?token={TOKEN}`. See   [Secure video playback](https://docs.mux.com/guides/secure-video-playback) for   details about creating tokens.  - `drm` playback IDs are protected with DRM technologies.   [See DRM documentation for more details](https://docs.mux.com/guides/protect-videos-with-drm). |
| `data.progress` | Progress | Yes | Detailed state information about the asset ingest process. |
| `data.progress.progress` | number | Yes | Represents the estimated completion percentage. Returns `0 - 100` when in `ingesting`, `transcoding`, `optimizing`, or `completed` state, and `-1` when in `live` or `errored` state. |
| `data.progress.state` | `ingesting` or `transcoding` or `optimizing` or `completed` or `live` or `errored` | Yes | The detailed state of the asset ingest process. This field is useful for relaying more granular processing information to end users when a [non-standard input is encountered](https://www.mux.com/docs/guides/minimize-processing-time#non-standard-input).  - `ingesting`: Asset is being ingested (initial processing before or after   transcoding). While in this state, the `progress` percentage will be 0. - `transcoding`: Asset is undergoing non-standard transcoding. For assets with a   `delivery_profile` of `hls_podcast`, the `progress` percentage runs from 0 to   50 while transcoding. - `optimizing`: Asset is finishing additional processing its `delivery_profile`   requires, such as measuring each rendition's bitrate for `hls_podcast` assets.   `status` stays `preparing`, and the `progress` percentage runs from 50 to 100. - `completed`: Asset processing is complete (`status` is `ready`). While in this   state, the `progress` percentage will be 100. - `live`: Asset is a live stream currently in progress. While in this state, the   `progress` percentage will be -1. - `errored`: Asset has encountered an error (`status` is `errored`). While in   this state, the `progress` percentage will be -1. |
| `data.recording_times` | array of RecordingTime | No | An array of individual live stream recording sessions. A recording session is created on each encoder connection during the live stream. Additionally any time slate media is inserted during brief interruptions in the live stream media or times when the live streaming software disconnects, a recording session representing the slate media will be added with a "slate" type. |
| `data.recording_times.duration` | number | No | The duration of the live stream recorded. The time value is in seconds. |
| `data.recording_times.started_at` | StartedAt | No |  |
| `data.recording_times.type` | `content` or `slate` | No | The type of media represented by the recording session, either `content` for normal stream content or `slate` for slate media inserted during stream interruptions. |
| `data.resolution_tier` | `audio-only` or `720p` or `1080p` or `1440p` or `2160p` | No | The resolution tier that the asset was ingested at, affecting billing for ingest & storage. This field also represents the highest resolution tier that the content can be delivered at, however the actual resolution may be lower depending on the device, bandwidth, and exact resolution of the uploaded asset. |
| `data.shots` | Shots | No | The results of generating shots on the video |
| `data.shots.created_at` | number | Yes |  |
| `data.shots.errors` | Errors | No | An object describing any errors encountered during the shot detection process. This field is only present when `status` is `errored`. |
| `data.shots.shots_manifest_url` | string | No | A URL to a JSON manifest describing the shot changes detected in the video along with shot preview images for each shot. This field is only present when `status` is `completed`. |
| `data.shots.status` | `pending` or `completed` or `errored` or `skipped` or `deleted` | Yes | The status of the shot detection process |
| `data.source_asset_id` | string | No | Asset Identifier of the video used as the source for creating the clip. |
| `data.static_renditions` | StaticRenditions | No | An object containing the current status of any static renditions (MP4s) for this asset. The object does not exist if no static renditions have been requested. See [Download your videos](https://docs.mux.com/guides/enable-static-mp4-renditions) for more information.  This object is populated by both the [Static Renditions API](https://www.mux.com/docs/guides/enable-static-mp4-renditions) and the deprecated `mp4_support` option, and the two report status differently:  - Renditions created with the Static Renditions API each carry their own `id`,   `status`, `type`, `resolution`, and `resolution_tier` in `files`. Track   progress per rendition using `files[].status`. - Renditions created with the deprecated `mp4_support` option share a single   aggregate `status` on this object, and their `files` entries do not include   the per-rendition fields above. |
| `data.static_renditions.files` | array of File | No | Array of file objects. |
| `data.static_renditions.status` | `ready` or `preparing` or `disabled` or `errored` | No | Indicates the aggregate status of MP4 renditions created with the deprecated `mp4_support` option. This field is only meaningful when `mp4_support` is enabled on the asset. For renditions created with the Static Renditions API, use the per-rendition `files[].status` field instead. |
| `data.status` | `preparing` or `ready` or `errored` | Yes | The status of the asset. |
| `data.test` | boolean | No | True means this live stream is a test asset. A test asset can help evaluate the Mux Video APIs without incurring any cost. There is no limit on number of test assets created. Test assets are watermarked with the Mux logo, limited to 10 seconds, and deleted after 24 hrs. |
| `data.thumbnail_time` | number | No | The media time within the asset used when a thumbnail without an explicit time is requested. |
| `data.tracks` | array of WebhookAssetEmbeddedTrack | No | The individual media tracks that make up an asset. |
| `data.tracks.auto_language_confidence` | number | No | The confidence value (0-1) of the determined language. This value only is available when automatic language detection is utilized in generated subtitles. |
| `data.tracks.closed_captions` | boolean | No | Indicates the track provides Subtitles for the Deaf or Hard-of-hearing (SDH). This parameter is only set tracks where `type` is `text` and `text_type` is `subtitles`. |
| `data.tracks.duration` | number | No | The duration in seconds of the track media. This parameter is not set for `text` type tracks. This field is optional and may not be set. The top level `duration` field of an asset will always be set. |
| `data.tracks.error` | Error | No | Object that describes any errors that happened when processing this asset. |
| `data.tracks.id` | string | No | Unique identifier for the Track |
| `data.tracks.language_code` | string | No | The language code value represents [BCP 47](https://tools.ietf.org/html/bcp47) specification compliant value, or 'auto'. For example, `en` for English or `en-US` for the US version of English. This parameter is only set for `text` and `audio` track types. During automatic language detection for generated subtitles, this value will be set to `auto` until the language is determined. |
| `data.tracks.max_channels` | number | No | The maximum number of audio channels the track supports. Only set for the `audio` type track. |
| `data.tracks.max_frame_rate` | number | No | The maximum frame rate available for the track. Only set for the `video` type track. This field may return `-1` if the frame rate of the input cannot be reliably determined. |
| `data.tracks.max_height` | number | No | The maximum height in pixels available for the track. Only set for the `video` type track. |
| `data.tracks.max_width` | number | No | The maximum width in pixels available for the track. Only set for the `video` type track. |
| `data.tracks.name` | string | No | The name of the track containing a human-readable description. The HLS manifest will associate a subtitle `text` or `audio` track with this value. For example, the value should be "English" for a subtitle text track for the `language_code` value of `en-US`. This parameter is only set for `text` and `audio` track types. |
| `data.tracks.passthrough` | string | No | Arbitrary user-supplied metadata set for the track either when creating the asset or track. This parameter is only set for `text` type tracks. Max 255 characters. |
| `data.tracks.primary` | boolean | No | For an audio track, indicates that this is the primary audio track, ingested from the main input for this asset. The primary audio track cannot be deleted. |
| `data.tracks.status` | `preparing` or `ready` or `errored` or `deleted` or `skipped` | No | The status of the track. `skipped` means the track was not created because the asset doesn't support it, for example generated subtitles on an asset with no audio. |
| `data.tracks.text_source` | `uploaded` or `embedded` or `generated_live` or `generated_live_final` or `generated_vod` | No | The source of the text contained in a Track of type `text`. Valid `text_source` values are listed below.  - `uploaded`: Tracks uploaded to Mux as caption or subtitle files using the   Create Asset Track API. - `embedded`: Tracks extracted from an embedded stream of CEA-608 closed   captions. - `generated_vod`: Tracks generated by automatic speech recognition on an   on-demand asset. - `generated_live`: Tracks generated by automatic speech recognition on a live   stream configured with `generated_subtitles`. If an Asset has both   `generated_live` and `generated_live_final` tracks that are `ready`, then only   the `generated_live_final` track will be included during playback. - `generated_live_final`: Tracks generated by automatic speech recognition on a   live stream using `generated_subtitles`. The accuracy, timing, and formatting   of these subtitles is improved compared to the corresponding `generated_live`   tracks. However, `generated_live_final` tracks will not be available in   `ready` status until the live stream ends. If an Asset has both   `generated_live` and `generated_live_final` tracks that are `ready`, then only   the `generated_live_final` track will be included during playback. |
| `data.tracks.text_type` | `subtitles` or `chapters` | No | This parameter is only set for `text` type tracks. |
| `data.tracks.type` | `video` or `audio` or `text` | No | The type of track |
| `data.upload_id` | string | No | Unique identifier for the Direct Upload. This is an optional parameter added when the asset is created from a direct upload. |
| `data.video_quality` | `basic` or `plus` or `premium` | No | The video quality controls the cost, quality, and available platform features for the asset. The default video quality for an account can be set in the Mux Dashboard. This field replaces the deprecated `encoding_tier` value. [See the video quality guide for more details.](https://docs.mux.com/guides/use-video-quality-levels) |

## Example

This example is the payload the Mux CLI sends for `mux webhooks trigger`, with fixed IDs. See `data/mux/examples/`.

```json
{
  "type": "video.asset.ready",
  "id": "8b9e7195-0000-4000-8000-000000000000",
  "created_at": "2026-12-15T00:00:00.000000Z",
  "object": {
    "type": "asset",
    "id": "c7f929eb9b612dabe9e781"
  },
  "environment": {
    "name": "Development",
    "id": "env-example"
  },
  "data": {
    "id": "c7f929eb9b612dabe9e781",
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
        "id": "f4ca4fc16c04a2e03e7e26",
        "status": "ready",
        "primary": true,
        "max_width": 1920,
        "max_height": 1080,
        "max_frame_rate": 29.97,
        "duration": 120.5
      },
      {
        "type": "audio",
        "id": "d62055a6b721860c8234d2",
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
        "id": "17cfc233c8c744e4313a5e",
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
| undeclared_field | `request_id` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `accessor` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `accessor_source` | The example sends this field, but the SDK type doesn't declare it. |

## Related

- [video/assets endpoints](../../endpoints/mux/video-assets.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
- [Publish a video when its asset is ready](../../guides/publish-when-asset-ready.md)
