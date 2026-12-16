---
id: mux.event.video.live_stream.disconnected
title: video.live_stream.disconnected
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

# video.live_stream.disconnected

Mux sends this event about a live stream. The `data` field holds a `WebhookLiveStream` object. The SDK type is `VideoLiveStreamDisconnectedWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `video.live_stream.disconnected` | Yes | Type for the webhook event |

## Payload: `data`

| Field | Type | Required | Description |
|---|---|---|---|
| `data.active_asset_id` | string | No | The Asset that is currently being created if there is an active broadcast. |
| `data.active_ingest_protocol` | `rtmp` or `srt` | No | The protocol used for the active ingest stream. This is only set when the live stream is active. |
| `data.audio_only` | boolean | No | The live stream only processes the audio track if the value is set to true. Mux drops the video track if broadcasted. |
| `data.connected` | boolean | No |  |
| `data.created_at` | number | Yes |  |
| `data.embedded_subtitles` | array of EmbeddedSubtitle | No | Describes the embedded closed caption configuration of the incoming live stream. |
| `data.embedded_subtitles.language_channel` | `cc1` or `cc2` or `cc3` or `cc4` | Yes | CEA-608 caption channel to read data from. |
| `data.embedded_subtitles.language_code` | string | Yes | The language of the closed caption stream. Value must be BCP 47 compliant. |
| `data.embedded_subtitles.name` | string | Yes | A name for this live stream closed caption track. |
| `data.embedded_subtitles.passthrough` | string | No | Arbitrary user-supplied metadata set for the live stream closed caption track. Max 255 characters. |
| `data.generated_subtitles` | array of GeneratedSubtitle | No | Configure the incoming live stream to include subtitles created with automatic speech recognition. Each Asset created from a live stream with `generated_subtitles` configured will automatically receive two text tracks. The first of these will have a `text_source` value of `generated_live`, and will be available with `ready` status as soon as the stream is live. The second text track will have a `text_source` value of `generated_live_final` and will contain subtitles with improved accuracy, timing, and formatting. However, `generated_live_final` tracks will not be available in `ready` status until the live stream ends. If an Asset has both `generated_live` and `generated_live_final` tracks that are `ready`, then only the `generated_live_final` track will be included during playback. |
| `data.generated_subtitles.language_code` | `en` or `en-US` or `es` or `fr` or `de` or `pt` or `it` | Yes | The language of the audio from which subtitles are generated. |
| `data.generated_subtitles.name` | string | Yes | A name for this live stream subtitle track. |
| `data.generated_subtitles.passthrough` | string | No | Arbitrary metadata set for the live stream subtitle track. Max 255 characters. |
| `data.generated_subtitles.transcription_vocabulary_ids` | array of string | No | Unique identifiers for existing Transcription Vocabularies to use while generating subtitles for the live stream. If the Transcription Vocabularies provided collectively have more than 1000 phrases, only the first 1000 phrases will be included. |
| `data.id` | string | Yes | Unique identifier for the Live Stream. Max 255 characters. |
| `data.latency_mode` | `low` or `reduced` or `standard` | Yes | Latency is the time from when the streamer transmits a frame of video to when you see it in the player. Set this as an alternative to setting low latency or reduced latency flags. |
| `data.low_latency` | boolean | No |  |
| `data.max_continuous_duration` | number | Yes | The time in seconds a live stream may be continuously active before being disconnected. Defaults to 12 hours. |
| `data.meta` | Meta | No | Customer provided metadata about this live stream.  Note: This metadata may be publicly available via the video player. Do not include PII or sensitive information. |
| `data.meta.title` | string | No | The live stream title. Max 512 code points. |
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
| `data.passthrough` | string | No | Arbitrary user-supplied metadata set for the asset. Max 255 characters. |
| `data.playback_ids` | array of PlaybackIds | No | An array of Playback ID objects. Use these to create HLS playback URLs. See [Play your videos](https://docs.mux.com/guides/play-your-videos) for more details. |
| `data.playback_ids.drm_configuration_id` | string | No | The DRM configuration used by this playback ID. Must only be set when `policy` is set to `drm`. |
| `data.playback_ids.id` | string | Yes | Unique identifier for the PlaybackID |
| `data.playback_ids.policy` | `public` or `signed` or `drm` | Yes | - `public` playback IDs are accessible by constructing an HLS URL like   `https://stream.mux.com/${PLAYBACK_ID}`  - `signed` playback IDs should be used with tokens   `https://stream.mux.com/${PLAYBACK_ID}?token={TOKEN}`. See   [Secure video playback](https://docs.mux.com/guides/secure-video-playback) for   details about creating tokens.  - `drm` playback IDs are protected with DRM technologies.   [See DRM documentation for more details](https://docs.mux.com/guides/protect-videos-with-drm). |
| `data.recent_asset_ids` | array of string | No | An array of strings with the most recent Asset IDs that were created from this Live Stream. The most recently generated Asset ID is the last entry in the list. |
| `data.reconnect_slate_url` | string | No | The URL of the image file that Mux should download and use as slate media during interruptions of the live stream media. This file will be downloaded each time a new recorded asset is created from the live stream. If this is not set, the default slate media will be used. |
| `data.reconnect_window` | number | No | When live streaming software disconnects from Mux, either intentionally or due to a drop in the network, the Reconnect Window is the time in seconds that Mux should wait for the streaming software to reconnect before considering the live stream finished and completing the recorded asset. **Max**: 1800s (30 minutes).  If not specified directly, Standard Latency streams have a Reconnect Window of 60 seconds; Reduced and Low Latency streams have a default of 0 seconds, or no Reconnect Window. For that reason, we suggest specifying a value other than zero for Reduced and Low Latency streams.  Reduced and Low Latency streams with a Reconnect Window greater than zero will insert slate media into the recorded asset while waiting for the streaming software to reconnect or when there are brief interruptions in the live stream media. When using a Reconnect Window setting higher than 60 seconds with a Standard Latency stream, we highly recommend enabling slate with the `use_slate_for_standard_latency` option. |
| `data.recording` | boolean | No |  |
| `data.reduced_latency` | boolean | No |  |
| `data.simulcast_targets` | array of SimulcastTarget | No | Each Simulcast Target contains configuration details to broadcast (or "restream") a live stream to a third-party streaming service. [See the Stream live to 3rd party platforms guide](https://docs.mux.com/guides/stream-live-to-3rd-party-platforms). |
| `data.simulcast_targets.error_severity` | `normal` or `fatal` | No | The severity of the error encountered by the simulcast target. This field is only set when the simulcast target is in the `errored` status. See the values of severities below and their descriptions.  - `normal`: The simulcast target encountered an error either while attempting to   connect to the third party live streaming service, or mid-broadcasting. A   simulcast may transition back into the broadcasting state if a connection with   the service can be re-established. - `fatal`: The simulcast target is incompatible with the current input to the   parent live stream. No further attempts to this simulcast target will be made   for the current live stream asset. |
| `data.simulcast_targets.id` | string | Yes | ID of the Simulcast Target |
| `data.simulcast_targets.passthrough` | string | No | Arbitrary user-supplied metadata set when creating a simulcast target. |
| `data.simulcast_targets.status` | `idle` or `starting` or `broadcasting` or `errored` | Yes | The current status of the simulcast target. See Statuses below for detailed description.  - `idle`: Default status. When the parent live stream is in disconnected status,   simulcast targets will be idle state. - `starting`: The simulcast target transitions into this state when the parent   live stream transition into connected state. - `broadcasting`: The simulcast target has successfully connected to the third   party live streaming service and is pushing video to that service. - `errored`: The simulcast target encountered an error either while attempting   to connect to the third party live streaming service, or mid-broadcasting.   When a simulcast target has this status it will have an `error_severity` field   with more details about the error. |
| `data.simulcast_targets.stream_key` | string | No | Stream Key represents a stream identifier on the third party live streaming service to send the parent live stream to. Only used for RTMP(s) simulcast destinations. |
| `data.simulcast_targets.url` | string | Yes | The RTMP(s) or SRT endpoint for a simulcast destination.  - For RTMP(s) destinations, this should include the application name for the   third party live streaming service, for example:   `rtmp://live.example.com/app`. - For SRT destinations, this should be a fully formed SRT connection string, for   example:   `srt://srt-live.example.com:1234?streamid={stream_key}&passphrase={srt_passphrase}`.  Note: SRT simulcast targets can only be used when an source is connected over SRT. |
| `data.srt_passphrase` | string | No | Unique key used for encrypting a stream to a Mux SRT endpoint. Max 64 characters. |
| `data.status` | `active` or `idle` or `disabled` | Yes | `idle` indicates that there is no active broadcast. `active` indicates that there is an active broadcast and `disabled` status indicates that no future RTMP streams can be published. |
| `data.stream_key` | string | Yes | Unique key used for streaming to a Mux RTMP endpoint. This should be considered as sensitive as credentials, anyone with this stream key can begin streaming. Max 64 characters. |
| `data.test` | boolean | No | True means this live stream is a test live stream. Test live streams can be used to help evaluate the Mux Video APIs for free. There is no limit on the number of test live streams, but they are watermarked with the Mux logo, and limited to 5 minutes. The test live stream is disabled after the stream is active for 5 mins and the recorded asset also deleted after 24 hours. |
| `data.use_slate_for_standard_latency` | boolean | No | By default, Standard Latency live streams do not have slate media inserted while waiting for live streaming software to reconnect to Mux. Setting this to true enables slate insertion on a Standard Latency stream. |

## Example

This example is the payload the Mux CLI sends for `mux webhooks trigger`, with fixed IDs. See `data/mux/examples/`.

```json
{
  "type": "video.live_stream.disconnected",
  "id": "cd073913-0000-4000-8000-000000000000",
  "created_at": "2026-12-15T00:00:00.000000Z",
  "object": {
    "type": "live-stream",
    "id": "58030219613dcb7fc1ad13"
  },
  "environment": {
    "name": "Development",
    "id": "env-example"
  },
  "data": {
    "id": "58030219613dcb7fc1ad13",
    "status": "disconnected",
    "created_at": 1797292800,
    "stream_key": "27fc1aa65a2992933a89c7",
    "playback_ids": [
      {
        "id": "c60bdae09a62e770f086aa",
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
| schema_error | `data/status` | 'disconnected' is not one of ['active', 'idle', 'disabled'] |
| undeclared_field | `request_id` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `accessor` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `accessor_source` | The example sends this field, but the SDK type doesn't declare it. |

## Related

- [video/live-streams endpoints](../../endpoints/mux/video-live-streams.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
