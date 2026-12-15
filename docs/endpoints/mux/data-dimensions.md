---
id: mux.endpoints.data.dimensions
title: data/dimensions endpoints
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
summary: 3 Mux operations in data/dimensions.
---

# data/dimensions endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| GET | `/data/v1/dimensions` | `client.data.dimensions.list()` | DimensionsResponse |
| GET | `/data/v1/dimensions/{DIMENSION_ID}` | `client.data.dimensions.listValues(dimensionID, { ...params })` | DimensionValuesBasePage |
| GET | `/data/v1/dimensions/{DIMENSION_ID}/elements` | `client.data.dimensions.listTraceElements(dimensionID, { ...params })` | DimensionValuesBasePage |
