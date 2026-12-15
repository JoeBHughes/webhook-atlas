---
id: mux.event.robots.v1.directive_run.completed
title: robots.v1.directive_run.completed
doc_type: event
platform: mux
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: true
source: "https://github.com/muxinc/mux-node-sdk/blob/608582f35084f9d597dc40ea9d8ec27ef1e6e320/src/resources/webhooks/webhooks.ts"
related:
  - mux.endpoints.robots.jobs
  - guide.verify-webhook-signatures
  - concept.webhook-envelopes
summary: Mux webhook event about a robots job.
---

# robots.v1.directive_run.completed

Mux sends this event about a robots job. The `data` field holds a `WebhookDirectiveRun` object. The SDK type is `RobotsV1DirectiveRunCompletedWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `robots.v1.directive_run.completed` | Yes | Type for the webhook event |

## Payload: `data`

| Field | Type | Required | Description |
|---|---|---|---|
| `data.completed_at` | number or null | Yes | Terminal Unix timestamp in seconds, or null while in progress. |
| `data.directive_id` | string | Yes | Opaque parent directive identifier (drv\_...). |
| `data.id` | string | Yes | Opaque run identifier (drvrun\_...). |
| `data.node_states` | array of DirectiveNodeDispatched or DirectiveNodeFailed or DirectiveNodeWaitingForResources or DirectiveNodeWaitingForSourceBindings | Yes | Per-binding state in configuration order. Failed nodes retain their reason diagnostic. |
| `data.started_at` | number | Yes | Run start Unix timestamp in seconds. |
| `data.status` | `pending` or `dispatching` or `running` or `waiting` or `completed` or `partial` or `errored` | Yes |  |
| `data.subject_id` | string | Yes | Bare Mux asset ID targeted by the run. |
| `data.trigger_source` | `manual` or `attachment` or `automation` or `None` | Yes | Server-managed run origin: manual for an API start, attachment for an explicit asset attachment, or automation for automatic asset selection. Attachment takes precedence when the same event also matches automation. An existing run retains its origin. |

## Example

The Mux CLI can't send this event type, so there's no tested example. See [Contract check results](../../reference/contract-findings.md).


## Related

- [robots/jobs endpoints](../../endpoints/mux/robots-jobs.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
