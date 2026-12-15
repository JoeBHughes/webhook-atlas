---
id: mux.event.robots.job.find_best_thumbnails.processing
title: robots.job.find_best_thumbnails.processing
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

# robots.job.find_best_thumbnails.processing

Mux sends this event about a robots job. The `data` field holds a `WebhookFindBestThumbnailsJobV0` object. The SDK type is `RobotsJobFindBestThumbnailsProcessingWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `robots.job.find_best_thumbnails.processing` | Yes | Type for the webhook event |

## Payload: `data`

| Field | Type | Required | Description |
|---|---|---|---|
| `data.created_at` | number | Yes | Unix timestamp (seconds) when the job was created. |
| `data.directive` | Directive | No | The directive run that dispatched this job. Absent for jobs created via direct API POST. |
| `data.directive.id` | string | Yes | ID of the directive that dispatched this job. |
| `data.directive.run_id` | string | Yes | ID of the specific directive run that dispatched this job. |
| `data.errors` | array of Error | No | Error details. Present when status is 'errored'. |
| `data.errors.code` | string | No | Identifies the specific condition that failed, when it has a public code. Absent for other failures. New codes may be added, so handle unknown values. |
| `data.errors.message` | string | Yes | Human-readable public error message. |
| `data.errors.retryable` | boolean | No | Whether retrying this job may resolve the error. |
| `data.errors.type` | string | Yes | Stable public error category identifier. New types may be added, so handle unknown values. |
| `data.id` | string | Yes | Unique job identifier. |
| `data.outputs` | Outputs | No | Workflow results. Present when status is 'completed'. |
| `data.outputs.asset_updates` | AssetUpdates | No | Recorded asset thumbnail update outcome. Omitted when no outcome was recorded, including historical jobs. |
| `data.outputs.best_thumbnails` | array of BestThumbnail | Yes | Selected candidate thumbnails from the original asset timeline, ordered best to worst by overall quality score. |
| `data.parameters` | Parameters | Yes |  |
| `data.parameters.asset_id` | string | Yes | The Mux asset ID of the video to find thumbnails for. |
| `data.parameters.max_thumbnails` | number | No | Maximum number of candidate thumbnails to return (1-5). Defaults to 5. |
| `data.parameters.output_steering` | OutputSteering | No | Curated output_steering controls for execution scope, thumbnail scoring strategy, explicit user intent, audience, campaign style, and scoring priorities. Scope is enforced; other controls guide model behavior but do not guarantee exact output. |
| `data.parameters.update_asset_thumbnail` | boolean | No | When true, the highest-scoring thumbnail's timestamp is written to the Mux asset's thumbnail_time once the job completes, making that frame the asset's default poster image. The new thumbnail will appear for some clients sooner than others, depending on local cache settings. Defaults to false. |
| `data.passthrough` | string | No | Arbitrary string supplied at creation, returned as-is. |
| `data.resources` | Resources | No | Related Mux resources linked to this job. |
| `data.resources.assets` | array of Asset | Yes | Mux assets associated with this job. |
| `data.status` | `pending` or `processing` or `completed` or `errored` or `cancelled` | Yes | Current job status. |
| `data.units_consumed` | number | Yes | Number of Mux AI units consumed by this job. |
| `data.updated_at` | number | Yes | Unix timestamp (seconds) of the job's last state transition (e.g. when it started processing or reached a terminal state). |
| `data.workflow` | `find-best-thumbnails` | Yes |  |

## Example

The Mux CLI can't send this event type, so there's no tested example. See [Contract check results](../../reference/contract-findings.md).


## Related

- [robots/jobs endpoints](../../endpoints/mux/robots-jobs.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
