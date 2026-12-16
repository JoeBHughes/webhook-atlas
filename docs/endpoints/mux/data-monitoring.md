---
id: mux.endpoints.data.monitoring
title: data/monitoring endpoints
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
summary: 6 Mux operations in data/monitoring.
---

# data/monitoring endpoints

Generated from the `api.md` files in Mux's official Node SDK.

| Method | Path | SDK call | Returns |
|---|---|---|---|
| GET | `/data/v1/monitoring/dimensions` | `client.data.monitoring.listDimensions()` | MonitoringListDimensionsResponse |
| GET | `/data/v1/monitoring/metrics` | `client.data.monitoring.metrics.list()` | MetricListResponse |
| GET | `/data/v1/monitoring/metrics/{MONITORING_METRIC_ID}/breakdown` | `client.data.monitoring.metrics.getBreakdown(monitoringMetricID, { ...params })` | MetricGetBreakdownResponse |
| GET | `/data/v1/monitoring/metrics/{MONITORING_METRIC_ID}/timeseries` | `client.data.monitoring.metrics.getTimeseries(monitoringMetricID, { ...params })` | MetricGetTimeseriesResponse |
| GET | `/data/v1/monitoring/metrics/{MONITORING_METRIC_ID}/breakdown-timeseries` | `client.data.monitoring.metrics.getBreakdownTimeseries(monitoringMetricID, { ...params })` | MetricGetBreakdownTimeseriesResponse |
| GET | `/data/v1/monitoring/metrics/{MONITORING_HISTOGRAM_METRIC_ID}/histogram-timeseries` | `client.data.monitoring.metrics.getHistogramTimeseries(monitoringHistogramMetricID, { ...params })` | MetricGetHistogramTimeseriesResponse |
