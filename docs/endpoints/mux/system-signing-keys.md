---
id: mux.endpoints.system.signing-keys
title: system/signing-keys endpoints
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
summary: 4 Mux operations in system/signing-keys.
---

# system/signing-keys endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| POST | `/system/v1/signing-keys` | `client.system.signingKeys.create()` | SigningKey |
| GET | `/system/v1/signing-keys` | `client.system.signingKeys.list({ ...params })` | SigningKeysBasePage |
| GET | `/system/v1/signing-keys/{SIGNING_KEY_ID}` | `client.system.signingKeys.retrieve(signingKeyID)` | SigningKey |
| DELETE | `/system/v1/signing-keys/{SIGNING_KEY_ID}` | `client.system.signingKeys.delete(signingKeyID)` | void |
