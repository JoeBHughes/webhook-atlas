---
id: twitch.endpoints.helix.channel_points
title: helix/channel_points endpoints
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
summary: 6 Twitch operations in helix/channel_points.
---

# helix/channel_points endpoints

Generated from the mock API in the official Twitch CLI.

| Method | Path | Scopes |
|---|---|---|
| GET | `/helix/channel_points/custom_rewards/redemptions` | `channel:read:redemptions`, `channel:manage:redemptions` |
| PATCH | `/helix/channel_points/custom_rewards/redemptions` | `channel:manage:redemptions` |
| GET | `/helix/channel_points/custom_rewards` | `channel:read:redemptions`, `channel:manage:redemptions` |
| POST | `/helix/channel_points/custom_rewards` | `channel:manage:redemptions` |
| DELETE | `/helix/channel_points/custom_rewards` | `channel:manage:redemptions` |
| PATCH | `/helix/channel_points/custom_rewards` | `channel:manage:redemptions` |
