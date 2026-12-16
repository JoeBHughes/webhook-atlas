---
id: mux.endpoints.video.drm-configurations
title: video/drm-configurations endpoints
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
summary: 2 Mux operations in video/drm-configurations.
---

# video/drm-configurations endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| GET | `/video/v1/drm-configurations` | `client.video.drmConfigurations.list({ ...params })` | DRMConfigurationsBasePage |
| GET | `/video/v1/drm-configurations/{DRM_CONFIGURATION_ID}` | `client.video.drmConfigurations.retrieve(drmConfigurationID)` | DRMConfiguration |
