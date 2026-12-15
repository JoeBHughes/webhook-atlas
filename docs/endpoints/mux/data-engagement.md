---
id: mux.endpoints.data.engagement
title: data/engagement endpoints
doc_type: endpoint
platform: mux
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: true
source: "https://github.com/muxinc/mux-node-sdk/blob/608582f35084f9d597dc40ea9d8ec27ef1e6e320/api.md"
related:
  - guide.verify-webhook-signatures
summary: 6 Mux operations in data/engagement.
---

# data/engagement endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| GET | `/data/v1/engagement/assets/{ASSET_ID}/heatmap` | `client.data.engagement.assets.heatmap(assetId, { ...params })` | AssetHeatmapResponse |
| GET | `/data/v1/engagement/assets/{ASSET_ID}/hotspots` | `client.data.engagement.assets.hotspots(assetId, { ...params })` | AssetHotspotsResponse |
| GET | `/data/v1/engagement/playback-ids/{PLAYBACK_ID}/heatmap` | `client.data.engagement.playbackIds.heatmap(playbackId, { ...params })` | PlaybackIdsHeatmapResponse |
| GET | `/data/v1/engagement/playback-ids/{PLAYBACK_ID}/hotspots` | `client.data.engagement.playbackIds.hotspots(playbackId, { ...params })` | PlaybackIdsHotspotsResponse |
| GET | `/data/v1/engagement/videos/{VIDEO_ID}/heatmap` | `client.data.engagement.videos.heatmap(videoID, { ...params })` | VideoHeatmapResponse |
| GET | `/data/v1/engagement/videos/{VIDEO_ID}/hotspots` | `client.data.engagement.videos.hotspots(videoID, { ...params })` | VideoHotspotsResponse |
