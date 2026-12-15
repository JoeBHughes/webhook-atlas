---
id: mux.endpoints.video.uploads
title: video/uploads endpoints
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
summary: 4 Mux operations in video/uploads.
---

# video/uploads endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| POST | `/video/v1/uploads` | `client.video.uploads.create({ ...params })` | Upload |
| GET | `/video/v1/uploads/{UPLOAD_ID}` | `client.video.uploads.retrieve(uploadID)` | Upload |
| PUT | `/video/v1/uploads/{UPLOAD_ID}/cancel` | `client.video.uploads.cancel(uploadID)` | Upload |
| GET | `/video/v1/uploads` | `client.video.uploads.list({ ...params })` | UploadsBasePage |
