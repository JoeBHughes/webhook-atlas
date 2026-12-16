---
id: mux.endpoints.data.incidents
title: data/incidents endpoints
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
summary: 3 Mux operations in data/incidents.
---

# data/incidents endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| GET | `/data/v1/incidents/{INCIDENT_ID}` | `client.data.incidents.retrieve(incidentID)` | IncidentResponse |
| GET | `/data/v1/incidents/{INCIDENT_ID}/related` | `client.data.incidents.listRelated(incidentID, { ...params })` | IncidentsBasePage |
| GET | `/data/v1/incidents` | `client.data.incidents.list({ ...params })` | IncidentsBasePage |
