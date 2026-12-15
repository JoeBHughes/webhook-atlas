---
id: mux.endpoints.data.video-views
title: data/video-views endpoints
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
summary: 2 Mux operations in data/video-views.
---

# data/video-views endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| GET | `/data/v1/video-views` | `client.data.videoViews.list({ ...params })` | AbridgedVideoViewsBasePage |
| GET | `/data/v1/video-views/{VIDEO_VIEW_ID}` | `client.data.videoViews.retrieve(videoViewID)` | VideoViewResponse |
