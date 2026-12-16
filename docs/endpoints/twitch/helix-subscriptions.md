---
id: twitch.endpoints.helix.subscriptions
title: helix/subscriptions endpoints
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
summary: 2 Twitch operations in helix/subscriptions.
---

# helix/subscriptions endpoints

Generated from the mock API in the official Twitch CLI.

| Method | Path | Scopes |
|---|---|---|
| GET | `/helix/subscriptions` | `channel:read:subscriptions` |
| GET | `/helix/subscriptions/user` | `user:read:subscriptions` |
