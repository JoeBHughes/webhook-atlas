---
id: mux.event.robots.directive_run.completed
title: robots.directive_run.completed
doc_type: event
platform: mux
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-16
generated: true
source: "https://github.com/muxinc/mux-node-sdk/blob/608582f35084f9d597dc40ea9d8ec27ef1e6e320/src/resources/webhooks/webhooks.ts"
related:
  - mux.endpoints.robots.jobs
  - guide.verify-webhook-signatures
  - concept.webhook-envelopes
summary: Mux webhook event about a robots job.
---

# robots.directive_run.completed

Mux sends this event about a robots job. The `data` field holds a `RobotsDirectiveRunCompletedWebhookEvent.Data` object. The SDK type is `RobotsDirectiveRunCompletedWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `robots.directive_run.completed` | Yes | Type for the webhook event |

## Payload: `data`

| Field | Type | Required | Description |
|---|---|---|---|
| `data.asset_id` | string | Yes | The Mux asset ID this run targeted. |
| `data.completed_at` | number or null | Yes | Unix timestamp (seconds) when the run reached terminal state. Null if still in progress. |
| `data.directive_id` | string | Yes | The directive this run belongs to (drv\_...). |
| `data.id` | string | Yes | Unique run identifier (drvrun\_...). |
| `data.node_states` | array of NodeStateDispatched or NodeStateFailed or NodeStateWaitingForResources or NodeStateWaitingForSourceWorkflow | Yes | Per-binding status entries, one per binding, in the order the bindings appear in `directive.workflows[]`. |
| `data.started_at` | number | Yes | Unix timestamp (seconds) when the run started. |
| `data.status` | `pending` or `dispatching` or `running` or `waiting` or `completed` or `partial` or `errored` | Yes | Run status. |

## Example

The Mux CLI can't send this event type, so there's no tested example. See [Contract check results](../../reference/contract-findings.md).


## Related

- [robots/jobs endpoints](../../endpoints/mux/robots-jobs.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
