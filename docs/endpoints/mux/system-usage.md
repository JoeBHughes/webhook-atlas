---
id: mux.endpoints.system.usage
title: system/usage endpoints
doc_type: endpoint
platform: mux
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-16
generated: true
source: "https://github.com/muxinc/mux-node-sdk/blob/608582f35084f9d597dc40ea9d8ec27ef1e6e320/api.md"
related:
  - guide.verify-webhook-signatures
summary: 1 Mux operation in system/usage.
---

# system/usage endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| GET | `/system/v1/usage/exports` | `client.system.usageExports.list({ ...params })` | UsageExportsResponse |
