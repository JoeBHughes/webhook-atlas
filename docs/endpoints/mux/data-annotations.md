---
id: mux.endpoints.data.annotations
title: data/annotations endpoints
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
summary: 5 Mux operations in data/annotations.
---

# data/annotations endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| GET | `/data/v1/annotations` | `client.data.annotations.list({ ...params })` | AnnotationsBasePage |
| GET | `/data/v1/annotations/{ANNOTATION_ID}` | `client.data.annotations.retrieve(annotationID)` | Annotation |
| POST | `/data/v1/annotations` | `client.data.annotations.create({ ...params })` | Annotation |
| DELETE | `/data/v1/annotations/{ANNOTATION_ID}` | `client.data.annotations.delete(annotationID)` | void |
| PATCH | `/data/v1/annotations/{ANNOTATION_ID}` | `client.data.annotations.update(annotationID, { ...params })` | Annotation |
