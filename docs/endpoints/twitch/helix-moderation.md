---
id: twitch.endpoints.helix.moderation
title: helix/moderation endpoints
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
summary: 11 Twitch operations in helix/moderation.
---

# helix/moderation endpoints

Generated from the mock API in the official Twitch CLI.

| Method | Path | Scopes |
|---|---|---|
| POST | `/helix/moderation/automod/message` | `moderator:manage:automod` |
| POST | `/helix/moderation/enforcements/status` | `moderation:read` |
| GET | `/helix/moderation/banned` | `moderation:read` |
| POST | `/helix/moderation/bans` | `moderator:manage:banned_users` |
| DELETE | `/helix/moderation/bans` | `moderator:manage:banned_users` |
| DELETE | `/helix/moderation/chat` | `moderator:manage:chat_messages` |
| GET | `/helix/moderation/moderators` | `moderation:read`, `channel:manage:moderators` |
| POST | `/helix/moderation/moderators` | `channel:manage:moderators` |
| DELETE | `/helix/moderation/moderators` | `channel:manage:moderators` |
| GET | `/helix/moderation/shield_mode` | `moderator:manage:shield_mode`, `moderator:read:shield_mode` |
| PUT | `/helix/moderation/shield_mode` | `moderator:manage:shield_mode` |
