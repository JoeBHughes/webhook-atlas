---
id: twitch.endpoints.helix.users
title: helix/users endpoints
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
summary: 5 Twitch operations in helix/users.
---

# helix/users endpoints

Generated from the mock API in the official Twitch CLI.

| Method | Path | Scopes |
|---|---|---|
| GET | `/helix/users/blocks` | `user:read:blocked_users`, `user:manage:blocked_users` |
| DELETE | `/helix/users/blocks` | `user:manage:blocked_users` |
| PUT | `/helix/users/blocks` | `user:manage:blocked_users` |
| GET | `/helix/users` | none listed |
| PUT | `/helix/users` | `user:edit` |
