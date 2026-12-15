---
id: mux.endpoints.data.subview-metrics
title: data/subview-metrics endpoints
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
summary: 6 Mux operations in data/subview-metrics.
---

# data/subview-metrics endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| GET | `/data/v1/subview-metrics/{METRIC_ID}/{SUBVIEW_TYPE}/overall` | `client.data.subviewMetrics.getOverallValues(metricID, subviewType, { ...params })` | SubviewOverallValuesResponse |
| GET | `/data/v1/subview-metrics/{METRIC_ID}/{SUBVIEW_TYPE}/breakdown` | `client.data.subviewMetrics.listBreakdownValues(metricID, subviewType, { ...params })` | SubviewBreakdownValuesBasePage |
| GET | `/data/v1/subview-metrics/{METRIC_ID}/{SUBVIEW_TYPE}/comparison` | `client.data.subviewMetrics.listComparisonValues(metricID, subviewType, { ...params })` | SubviewComparisonValuesResponse |
| GET | `/data/v1/subview-metrics/{METRIC_ID}/{SUBVIEW_TYPE}/breakdown-timeseries` | `client.data.subviewMetrics.getBreakdownTimeseries(metricID, subviewType, { ...params })` | SubviewBreakdownTimeseriesResponse |
| GET | `/data/v1/subview-metrics/{SUBVIEW_TYPE}/dimensions` | `client.data.subviewMetrics.listDimensions(subviewType)` | SubviewDimensionsResponse |
| GET | `/data/v1/subview-metrics/{SUBVIEW_TYPE}/dimensions/{DIMENSION_NAME}` | `client.data.subviewMetrics.listDimensionValues(subviewType, dimensionName, { ...params })` | SubviewDimensionValuesBasePage |
