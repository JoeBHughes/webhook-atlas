---
id: twitch.endpoints.helix.schedule
title: helix/schedule endpoints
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
summary: 6 Twitch operations in helix/schedule.
---

# helix/schedule endpoints

Generated from the mock API in the official Twitch CLI.

| Method | Path | Scopes |
|---|---|---|
| GET | `/helix/schedule/icalendar` | none listed |
| GET | `/helix/schedule` | none listed |
| POST | `/helix/schedule/segment` | `channel:manage:schedule` |
| DELETE | `/helix/schedule/segment` | `channel:manage:schedule` |
| PATCH | `/helix/schedule/segment` | `channel:manage:schedule` |
| PATCH | `/helix/schedule/settings` | `channel:manage:schedule` |
