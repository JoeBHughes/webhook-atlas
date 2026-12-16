---
id: mux.endpoints.data.metrics
title: data/metrics endpoints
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
summary: 5 Mux operations in data/metrics.
---

# data/metrics endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| GET | `/data/v1/metrics/comparison` | `client.data.metrics.list({ ...params })` | AllMetricValuesResponse |
| GET | `/data/v1/metrics/{METRIC_ID}/breakdown` | `client.data.metrics.listBreakdownValues(metricID, { ...params })` | BreakdownValuesBasePage |
| GET | `/data/v1/metrics/{METRIC_ID}/overall` | `client.data.metrics.getOverallValues(metricID, { ...params })` | OverallValuesResponse |
| GET | `/data/v1/metrics/{METRIC_ID}/insights` | `client.data.metrics.getInsights(metricID, { ...params })` | InsightsResponse |
| GET | `/data/v1/metrics/{METRIC_ID}/timeseries` | `client.data.metrics.getTimeseries(metricID, { ...params })` | MetricTimeseriesDataResponse |
