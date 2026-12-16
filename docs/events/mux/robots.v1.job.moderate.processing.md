---
id: mux.event.robots.v1.job.moderate.processing
title: robots.v1.job.moderate.processing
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

# robots.v1.job.moderate.processing

Mux sends this event about a robots job. The `data` field holds a `WebhookModerateJob` object. The SDK type is `RobotsV1JobModerateProcessingWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `robots.v1.job.moderate.processing` | Yes | Type for the webhook event |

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
| `data.outputs.exceeds_threshold` | boolean | Yes | True if any category's max score exceeds its configured threshold. |
| `data.outputs.flagged_action` | FlaggedAction | No | Present only when on_flagged was set and exceeds_threshold was true. Records the action taken and which playback IDs were deleted. |
| `data.outputs.max_scores` | MaxScores | Yes | Highest scores across every moderated thumbnail and transcript window for each category. |
| `data.outputs.thumbnail_moderation` | ThumbnailModeration | Yes | Outcome of thumbnail moderation. |
| `data.outputs.thumbnail_scores` | array of ThumbnailScore | Yes | Per-thumbnail moderation scores. Empty for audio-only assets. |
| `data.outputs.transcript_moderation` | TranscriptModeration | Yes | Outcome of transcript moderation. |
| `data.outputs.transcript_scores` | array of TranscriptScore | Yes | Per-window transcript moderation scores. Empty when transcript moderation was skipped. |
| `data.parameters` | Parameters | Yes |  |
| `data.parameters.asset_id` | string | Yes | The Mux asset ID of the video to moderate. |
| `data.parameters.include_transcript` | boolean | No | Whether to moderate the asset's caption transcript in addition to sampled thumbnails. Applies to video assets with a ready caption track; audio-only assets are always moderated on their transcript. Set to false to moderate thumbnails only. |
| `data.parameters.language_code` | string | No | BCP 47 language code of the caption source. An explicit language must match a ready source exactly, including case; for example, en does not match en-US. Translation target exclusion and track replacement instead compare base languages case-insensitively. When omitted, automatic selection applies. Uses the first ready subtitle in asset track order without English preference. Audio-only assets with one ready text track lacking subtitle metadata can use that legacy transcript. If no ready track matches, the request is rejected. Ignored for video assets when include_transcript is false. |
| `data.parameters.max_samples` | number | No | Maximum number of thumbnails to sample. Acts as a cap — if sampling_interval produces fewer samples than this limit, the interval is respected; otherwise samples are evenly distributed with first and last frames pinned. |
| `data.parameters.on_flagged` | OnFlagged | No | Optional action taken automatically when exceeds_threshold is true. When omitted, the job only reports scores and takes no action. Note: in a directive run that targets the same asset with other workflows, deleting playback IDs can break sibling workflows that need a playback ID. |
| `data.parameters.output_steering` | OutputSteering | No | Curated controls that optionally restrict moderation to an asset time range. |
| `data.parameters.sampling_interval` | number | No | Interval, in seconds, between sampled thumbnails. Minimum 5 seconds. When max_samples is also set, the actual sampling density is the more restrictive of the two constraints. |
| `data.parameters.thresholds` | Thresholds | No | Score thresholds that determine whether content is flagged. When combined with sampling_interval or max_samples, the exceeds_threshold flag reflects whether any category's highest observed score exceeds its configured threshold. Defaults to {sexual: 0.7, violence: 0.8}. |
| `data.passthrough` | string | No | Arbitrary string supplied at creation, returned as-is. |
| `data.resources` | Resources | No | Related Mux resources linked to this job. |
| `data.resources.assets` | array of Asset | Yes | Mux assets associated with this job. |
| `data.status` | `pending` or `processing` or `completed` or `errored` or `cancelled` | Yes | Current job status. |
| `data.units_consumed` | number | Yes | Number of Mux AI units consumed by this job. |
| `data.updated_at` | number | Yes | Unix timestamp (seconds) of the job's last state transition (e.g. when it started processing or reached a terminal state). |
| `data.workflow` | `moderate` | Yes |  |

## Example

The Mux CLI can't send this event type, so there's no tested example. See [Contract check results](../../reference/contract-findings.md).


## Related

- [robots/jobs endpoints](../../endpoints/mux/robots-jobs.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
