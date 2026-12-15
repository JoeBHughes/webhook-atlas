---
id: mux.event.robots.v1.job.summarize.processing
title: robots.v1.job.summarize.processing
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

# robots.v1.job.summarize.processing

Mux sends this event about a robots job. The `data` field holds a `WebhookSummarizeJob` object. The SDK type is `RobotsV1JobSummarizeProcessingWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `robots.v1.job.summarize.processing` | Yes | Type for the webhook event |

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
| `data.outputs` | Outputs | No | Workflow results. Present when status is completed. |
| `data.outputs.asset_updates` | AssetUpdates | No | Recorded asset title update outcome. Omitted when no outcome was recorded, including historical jobs. |
| `data.outputs.description` | string | Yes | Generated description of the video content (typically 2-4 sentences). |
| `data.outputs.tags` | array of string | Yes | Generated keyword tags for the video. |
| `data.outputs.title` | string | Yes | Generated title capturing the essence of the video. |
| `data.parameters` | Parameters | Yes |  |
| `data.parameters.asset_id` | string | Yes | The Mux asset ID of the video to summarize. |
| `data.parameters.description_length` | number | No | Maximum description length in words. |
| `data.parameters.language_code` | string | No | BCP 47 language code of the caption source. An explicit language must match a ready source exactly, including case; for example, en does not match en-US. Translation target exclusion and track replacement instead compare base languages case-insensitively. When omitted, automatic selection applies. Uses the first ready subtitle in asset track order without English preference. Audio-only assets with one ready text track lacking subtitle metadata can use that legacy transcript. |
| `data.parameters.output_language_code` | string | No | BCP 47 language code for the generated summary output (e.g. "en", "fr", "ja"). Auto-detected from the transcript if omitted. |
| `data.parameters.output_steering` | OutputSteering | No | Curated output_steering controls for execution scope, summary style, audience, brand terminology, and tag taxonomy. Scope is enforced; other controls guide model behavior but do not guarantee exact output. |
| `data.parameters.tag_count` | number | No | Maximum number of tags to include in the generated output. Defaults to 10. |
| `data.parameters.title_length` | number | No | Maximum title length in words. |
| `data.parameters.tone` | `neutral` or `playful` or `professional` | No | Tone for the generated summary. "neutral" for straightforward analysis, "playful" for witty and conversational, "professional" for executive-level reporting. |
| `data.parameters.update_asset_meta` | boolean | No | When true, the generated title is written to the Mux asset's metadata (asset.meta.title) once the summary completes. Defaults to false. Best-effort: a metadata-write failure does not fail the summary. Check outputs.asset_updates.title for the outcome. |
| `data.passthrough` | string | No | Arbitrary string supplied at creation, returned as-is. |
| `data.resources` | Resources | No | Related Mux resources linked to this job. |
| `data.resources.assets` | array of Asset | Yes | Mux assets associated with this job. |
| `data.status` | `pending` or `processing` or `completed` or `errored` or `cancelled` | Yes | Current job status. |
| `data.units_consumed` | number | Yes | Number of Mux AI units consumed by this job. |
| `data.updated_at` | number | Yes | Unix timestamp (seconds) of the job's last state transition (e.g. when it started processing or reached a terminal state). |
| `data.workflow` | `summarize` | Yes |  |

## Example

The Mux CLI can't send this event type, so there's no tested example. See [Contract check results](../../reference/contract-findings.md).


## Related

- [robots/jobs endpoints](../../endpoints/mux/robots-jobs.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
