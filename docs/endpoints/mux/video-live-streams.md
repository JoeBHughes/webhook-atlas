---
id: mux.endpoints.video.live-streams
title: video/live-streams endpoints
doc_type: endpoint
platform: mux
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-16
generated: true
source: "https://github.com/muxinc/mux-node-sdk/blob/608582f35084f9d597dc40ea9d8ec27ef1e6e320/api.md"
related:
  - guide.verify-webhook-signatures
summary: 19 Mux operations in video/live-streams.
---

# video/live-streams endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| POST | `/video/v1/live-streams` | `client.video.liveStreams.create({ ...params })` | LiveStream |
| GET | `/video/v1/live-streams` | `client.video.liveStreams.list({ ...params })` | LiveStreamsBasePage |
| GET | `/video/v1/live-streams/{LIVE_STREAM_ID}` | `client.video.liveStreams.retrieve(liveStreamId)` | LiveStream |
| DELETE | `/video/v1/live-streams/{LIVE_STREAM_ID}` | `client.video.liveStreams.delete(liveStreamId)` | void |
| PATCH | `/video/v1/live-streams/{LIVE_STREAM_ID}` | `client.video.liveStreams.update(liveStreamId, { ...params })` | LiveStream |
| POST | `/video/v1/live-streams/{LIVE_STREAM_ID}/playback-ids` | `client.video.liveStreams.createPlaybackId(liveStreamId, { ...params })` | PlaybackId |
| GET | `/video/v1/live-streams/{LIVE_STREAM_ID}/playback-ids/{PLAYBACK_ID}` | `client.video.liveStreams.retrievePlaybackId(liveStreamId, playbackId)` | PlaybackId |
| DELETE | `/video/v1/live-streams/{LIVE_STREAM_ID}/playback-ids/{PLAYBACK_ID}` | `client.video.liveStreams.deletePlaybackId(liveStreamId, playbackId)` | void |
| POST | `/video/v1/live-streams/{LIVE_STREAM_ID}/reset-stream-key` | `client.video.liveStreams.resetStreamKey(liveStreamId)` | LiveStream |
| PUT | `/video/v1/live-streams/{LIVE_STREAM_ID}/complete` | `client.video.liveStreams.complete(liveStreamId)` | void |
| PUT | `/video/v1/live-streams/{LIVE_STREAM_ID}/disable` | `client.video.liveStreams.disable(liveStreamId)` | void |
| PUT | `/video/v1/live-streams/{LIVE_STREAM_ID}/enable` | `client.video.liveStreams.enable(liveStreamId)` | void |
| PUT | `/video/v1/live-streams/{LIVE_STREAM_ID}/embedded-subtitles` | `client.video.liveStreams.updateEmbeddedSubtitles(liveStreamId, { ...params })` | LiveStream |
| PUT | `/video/v1/live-streams/{LIVE_STREAM_ID}/generated-subtitles` | `client.video.liveStreams.updateGeneratedSubtitles(liveStreamId, { ...params })` | LiveStream |
| POST | `/video/v1/live-streams/{LIVE_STREAM_ID}/simulcast-targets` | `client.video.liveStreams.createSimulcastTarget(liveStreamId, { ...params })` | SimulcastTarget |
| DELETE | `/video/v1/live-streams/{LIVE_STREAM_ID}/simulcast-targets/{SIMULCAST_TARGET_ID}` | `client.video.liveStreams.deleteSimulcastTarget(liveStreamId, simulcastTargetId)` | void |
| GET | `/video/v1/live-streams/{LIVE_STREAM_ID}/simulcast-targets/{SIMULCAST_TARGET_ID}` | `client.video.liveStreams.retrieveSimulcastTarget(liveStreamId, simulcastTargetId)` | SimulcastTarget |
| PUT | `/video/v1/live-streams/{LIVE_STREAM_ID}/new-asset-settings/static-renditions` | `client.video.liveStreams.updateNewAssetSettingsStaticRenditions(liveStreamId, { ...params })` | LiveStream |
| DELETE | `/video/v1/live-streams/{LIVE_STREAM_ID}/new-asset-settings/static-renditions` | `client.video.liveStreams.deleteNewAssetSettingsStaticRenditions(liveStreamId)` | void |
