---
id: twitch.endpoints.helix.channels
title: helix/channels endpoints
doc_type: endpoint
platform: twitch
audience:
  - partner-engineer
api_version: helix
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: true
source: "https://github.com/twitchdev/twitch-cli/tree/fd7dac646eea56c9ac9c1d36893e611de855c21e/internal/mock_api"
related:
  - guide.verify-webhook-signatures
summary: 9 Twitch operations in helix/channels.
---

# helix/channels endpoints

Generated from the mock API in the official Twitch CLI.

| Method | Path | Scopes |
|---|---|---|
| POST | `/helix/channels/commercial` | `channel:edit:commercial` |
| GET | `/helix/channels/editors` | `channel:read:editors` |
| GET | `/helix/channels/followed` | `user:read:follows` |
| GET | `/helix/channels/followers` | `moderator:read:followers` |
| GET | `/helix/channels` | none listed |
| PATCH | `/helix/channels` | `channel:manage:broadcast` |
| GET | `/helix/channels/vips` | `channel:read:vips`, `channel:manage:vips` |
| POST | `/helix/channels/vips` | `channel:manage:vips` |
| DELETE | `/helix/channels/vips` | `channel:manage:vips` |
