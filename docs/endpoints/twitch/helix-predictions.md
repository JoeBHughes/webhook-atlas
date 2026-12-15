---
id: twitch.endpoints.helix.predictions
title: helix/predictions endpoints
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
summary: 3 Twitch operations in helix/predictions.
---

# helix/predictions endpoints

Generated from the mock API in the official Twitch CLI.

| Method | Path | Scopes |
|---|---|---|
| GET | `/helix/predictions` | `channel:read:predictions`, `channel:manage:predictions` |
| POST | `/helix/predictions` | `channel:manage:predictions` |
| PATCH | `/helix/predictions` | `channel:manage:predictions` |
