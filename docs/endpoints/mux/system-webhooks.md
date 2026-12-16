---
id: mux.endpoints.system.webhooks
title: system/webhooks endpoints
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
summary: 5 Mux operations in system/webhooks.
---

# system/webhooks endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| POST | `/system/v1/webhooks` | `client.system.webhooks.create({ ...params })` | Webhook |
| GET | `/system/v1/webhooks` | `client.system.webhooks.list({ ...params })` | WebhooksBasePage |
| GET | `/system/v1/webhooks/{WEBHOOK_ID}` | `client.system.webhooks.retrieve(webhookID)` | Webhook |
| PATCH | `/system/v1/webhooks/{WEBHOOK_ID}` | `client.system.webhooks.update(webhookID, { ...params })` | Webhook |
| DELETE | `/system/v1/webhooks/{WEBHOOK_ID}` | `client.system.webhooks.delete(webhookID)` | void |
