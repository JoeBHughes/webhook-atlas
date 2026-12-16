---
id: mux.endpoints.video.playback-restrictions
title: video/playback-restrictions endpoints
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
summary: 6 Mux operations in video/playback-restrictions.
---

# video/playback-restrictions endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| POST | `/video/v1/playback-restrictions` | `client.video.playbackRestrictions.create({ ...params })` | PlaybackRestriction |
| GET | `/video/v1/playback-restrictions` | `client.video.playbackRestrictions.list({ ...params })` | PlaybackRestrictionsBasePage |
| DELETE | `/video/v1/playback-restrictions/{PLAYBACK_RESTRICTION_ID}` | `client.video.playbackRestrictions.delete(playbackRestrictionID)` | void |
| GET | `/video/v1/playback-restrictions/{PLAYBACK_RESTRICTION_ID}` | `client.video.playbackRestrictions.retrieve(playbackRestrictionID)` | PlaybackRestriction |
| PUT | `/video/v1/playback-restrictions/{PLAYBACK_RESTRICTION_ID}/referrer` | `client.video.playbackRestrictions.updateReferrer(playbackRestrictionID, { ...params })` | PlaybackRestriction |
| PUT | `/video/v1/playback-restrictions/{PLAYBACK_RESTRICTION_ID}/user_agent` | `client.video.playbackRestrictions.updateUserAgent(playbackRestrictionID, { ...params })` | PlaybackRestriction |
