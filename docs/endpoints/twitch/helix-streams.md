---
id: twitch.endpoints.helix.streams
title: helix/streams endpoints
doc_type: endpoint
platform: twitch
audience:
  - partner-engineer
api_version: helix
lifecycle: current
owner: docs-platform
last_verified: 2026-12-16
generated: true
source: "https://github.com/twitchdev/twitch-cli/tree/fd7dac646eea56c9ac9c1d36893e611de855c21e/internal/mock_api"
related:
  - guide.verify-webhook-signatures
summary: 5 Twitch operations in helix/streams.
---

# helix/streams endpoints

Generated from the mock API in the official Twitch CLI.

| Method | Path | Scopes |
|---|---|---|
| GET | `/helix/streams/followed` | `user:read:follows`, `user:edit:follows` |
| GET | `/helix/streams/markers` | `user:read:broadcast`, `channel:manage:broadcast` |
| POST | `/helix/streams/markers` | `channel:manage:broadcast` |
| GET | `/helix/streams/key` | `channel:read:stream_key` |
| GET | `/helix/streams` | none listed |
