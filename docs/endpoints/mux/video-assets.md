---
id: mux.endpoints.video.assets
title: video/assets endpoints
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
summary: 21 Mux operations in video/assets.
---

# video/assets endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| POST | `/video/v1/assets` | `client.video.assets.create({ ...params })` | Asset |
| GET | `/video/v1/assets` | `client.video.assets.list({ ...params })` | AssetsCursorPage |
| GET | `/video/v1/assets/{ASSET_ID}` | `client.video.assets.retrieve(assetId)` | Asset |
| DELETE | `/video/v1/assets/{ASSET_ID}` | `client.video.assets.delete(assetId)` | void |
| PATCH | `/video/v1/assets/{ASSET_ID}` | `client.video.assets.update(assetId, { ...params })` | Asset |
| GET | `/video/v1/assets/{ASSET_ID}/playback-ids/{PLAYBACK_ID}` | `client.video.assets.retrievePlaybackId(assetId, playbackId)` | PlaybackId |
| POST | `/video/v1/assets/{ASSET_ID}/playback-ids` | `client.video.assets.createPlaybackId(assetId, { ...params })` | PlaybackId |
| DELETE | `/video/v1/assets/{ASSET_ID}/playback-ids/{PLAYBACK_ID}` | `client.video.assets.deletePlaybackId(assetId, playbackId)` | void |
| POST | `/video/v1/assets/{ASSET_ID}/tracks` | `client.video.assets.createTrack(assetId, { ...params })` | Track |
| DELETE | `/video/v1/assets/{ASSET_ID}/tracks/{TRACK_ID}` | `client.video.assets.deleteTrack(assetId, trackId)` | void |
| PATCH | `/video/v1/assets/{ASSET_ID}/tracks/{TRACK_ID}` | `client.video.assets.updateTrack(assetId, trackId, { ...params })` | Track |
| POST | `/video/v1/assets/{ASSET_ID}/tracks/{TRACK_ID}/generate-subtitles` | `client.video.assets.generateSubtitles(assetId, trackId, { ...params })` | AssetGenerateSubtitlesResponse |
| GET | `/video/v1/assets/{ASSET_ID}/input-info` | `client.video.assets.retrieveInputInfo(assetId)` | AssetRetrieveInputInfoResponse |
| PUT | `/video/v1/assets/{ASSET_ID}/mp4-support` | `client.video.assets.updateMP4Support(assetId, { ...params })` | Asset |
| PUT | `/video/v1/assets/{ASSET_ID}/master-access` | `client.video.assets.updateMasterAccess(assetId, { ...params })` | Asset |
| POST | `/video/v1/assets/{ASSET_ID}/static-renditions` | `client.video.assets.createStaticRendition(assetId, { ...params })` | StaticRendition |
| DELETE | `/video/v1/assets/{ASSET_ID}/static-renditions/{STATIC_RENDITION_ID}` | `client.video.assets.deleteStaticRendition(assetId, staticRenditionId)` | void |
| GET | `/video/v1/assets/{ASSET_ID}/shots` | `client.video.assets.retrieveShots(assetId)` | AssetShots |
| POST | `/video/v1/assets/{ASSET_ID}/shots` | `client.video.assets.generateShots(assetId)` | AssetShots |
| DELETE | `/video/v1/assets/{ASSET_ID}/shots` | `client.video.assets.deleteShots(assetId)` | void |
| DELETE | `/video/v1/assets/{ASSET_ID}/thumbnail-time` | `client.video.assets.deleteThumbnailTime(assetId)` | void |
