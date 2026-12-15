---
id: mux.endpoints.robots.directives
title: robots/directives endpoints
doc_type: endpoint
platform: mux
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: true
source: "https://github.com/muxinc/mux-node-sdk/blob/608582f35084f9d597dc40ea9d8ec27ef1e6e320/api.md"
related:
  - guide.verify-webhook-signatures
summary: 15 Mux operations in robots/directives.
---

# robots/directives endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| POST | `/robots/v1/directives` | `client.robots.directives.create({ ...params })` | Directive |
| GET | `/robots/v1/directives` | `client.robots.directives.list({ ...params })` | DirectiveListResponsesBasePage |
| GET | `/robots/v1/directives/{DIRECTIVE_ID}` | `client.robots.directives.retrieve(directiveID)` | Directive |
| PATCH | `/robots/v1/directives/{DIRECTIVE_ID}` | `client.robots.directives.update(directiveID, { ...params })` | Directive |
| DELETE | `/robots/v1/directives/{DIRECTIVE_ID}` | `client.robots.directives.delete(directiveID)` | void |
| POST | `/robots/v1/directives/{DIRECTIVE_ID}/runs` | `client.robots.directives.runs.create(directiveID, { ...params })` | DirectiveRun |
| GET | `/robots/v1/directives/{DIRECTIVE_ID}/runs` | `client.robots.directives.runs.list(directiveID, { ...params })` | DirectiveRunsBasePage |
| GET | `/robots/v1/directives/{DIRECTIVE_ID}/runs/{RUN_ID}` | `client.robots.directives.runs.retrieve(directiveID, runID)` | DirectiveRun |
| POST | `/robots/v0/directives` | `client.robotsV0.directives.create({ ...params })` | Directive |
| GET | `/robots/v0/directives` | `client.robotsV0.directives.list({ ...params })` | DirectivesBasePage |
| GET | `/robots/v0/directives/{DIRECTIVE_ID}` | `client.robotsV0.directives.retrieve(directiveID)` | Directive |
| DELETE | `/robots/v0/directives/{DIRECTIVE_ID}` | `client.robotsV0.directives.delete(directiveID)` | void |
| POST | `/robots/v0/directives/{DIRECTIVE_ID}/runs` | `client.robotsV0.directives.runs.create(directiveID, { ...params })` | DirectiveRun |
| GET | `/robots/v0/directives/{DIRECTIVE_ID}/runs` | `client.robotsV0.directives.runs.list(directiveID, { ...params })` | DirectiveRunDetailsBasePage |
| GET | `/robots/v0/directives/{DIRECTIVE_ID}/runs/{RUN_ID}` | `client.robotsV0.directives.runs.retrieve(directiveID, runID)` | DirectiveRunDetail |
