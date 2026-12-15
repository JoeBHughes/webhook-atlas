---
id: twitch.endpoints.helix.chat
title: helix/chat endpoints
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
summary: 12 Twitch operations in helix/chat.
---

# helix/chat endpoints

Generated from the mock API in the official Twitch CLI.

| Method | Path | Scopes |
|---|---|---|
| POST | `/helix/chat/announcements` | `moderator:manage:announcements` |
| GET | `/helix/chat/badges` | none listed |
| GET | `/helix/chat/chatters` | `moderator:read:chatters` |
| GET | `/helix/chat/color` | none listed |
| PUT | `/helix/chat/color` | `user:manage:chat_color` |
| GET | `/helix/chat/emotes/set` | none listed |
| GET | `/helix/chat/emotes` | none listed |
| GET | `/helix/chat/badges/global` | none listed |
| GET | `/helix/chat/emotes/global` | none listed |
| GET | `/helix/chat/settings` | none listed |
| PATCH | `/helix/chat/settings` | `moderator:manage:chat_settings` |
| POST | `/helix/chat/shoutouts` | `moderator:manage:shoutouts` |
