---
id: mux.assets.playback-urls
title: Mux playback asset URLs
doc_type: asset
platform: mux
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: true
source: "https://github.com/muxinc/mux-node-sdk/blob/main/src/resources/video/api.md"
related:
  - mux.event.video.asset.ready
  - guide.publish-when-asset-ready
summary: "The files Mux serves for each playback ID: stream, thumbnails, storyboards, captions."
---

# Mux playback asset URLs

Once an asset is ready, each playback ID gives you a set of files: the HLS stream, thumbnails, animated previews, storyboards and text tracks. The paths below are relative to the playback host, and the SDK calls fetch them for you.

| Asset | Path | SDK call |
|---|---|---|
| thumbnail | `/{PLAYBACK_ID}/thumbnail.{EXTENSION}` | `client.video.playback.thumbnail(playbackId, extension, { ...params })` |
| animated | `/{PLAYBACK_ID}/animated.{EXTENSION}` | `client.video.playback.animated(playbackId, extension, { ...params })` |
| storyboard | `/{PLAYBACK_ID}/storyboard.{EXTENSION}` | `client.video.playback.storyboard(playbackId, extension, { ...params })` |
| storyboardVtt | `/{PLAYBACK_ID}/storyboard.vtt` | `client.video.playback.storyboardVtt(playbackId, { ...params })` |
| storyboardMeta | `/{PLAYBACK_ID}/storyboard.json` | `client.video.playback.storyboardMeta(playbackId, { ...params })` |
| hls | `/{PLAYBACK_ID}.m3u8` | `client.video.playback.hls(playbackId, { ...params })` |
| staticRendition | `/{PLAYBACK_ID}/{FILENAME}` | `client.video.playback.staticRendition(playbackId, filename, { ...params })` |
| track | `/{PLAYBACK_ID}/text/{TRACK_ID}.vtt` | `client.video.playback.track(playbackId, trackId, { ...params })` |
| transcript | `/{PLAYBACK_ID}/text/{TRACK_ID}.txt` | `client.video.playback.transcript(playbackId, trackId, { ...params })` |
| chapters | `/{PLAYBACK_ID}/chapters/{TRACK_ID}.json` | `client.video.playback.chapters(playbackId, trackId, { ...params })` |

Get the playback ID from `data.playback_ids` in the [`video.asset.ready`](../events/mux/video.asset.ready.md) event.
