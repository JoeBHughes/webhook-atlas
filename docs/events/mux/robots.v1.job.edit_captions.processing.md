---
id: mux.event.robots.v1.job.edit_captions.processing
title: robots.v1.job.edit_captions.processing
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

# robots.v1.job.edit_captions.processing

Mux sends this event about a robots job. The `data` field holds a `WebhookEditCaptionsJob` object. The SDK type is `RobotsV1JobEditCaptionsProcessingWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `robots.v1.job.edit_captions.processing` | Yes | Type for the webhook event |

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
| `data.outputs.replaced_track_ids` | array of string | No | IDs of tracks deleted during replacement. Omitted when no deletions were recorded; historical jobs may lack this information. |
| `data.outputs.temporary_vtt_url` | string | No | Temporary pre-signed URL for downloading the edited VTT file. Expires 7 days after the job completes. |
| `data.outputs.total_replacement_count` | number | Yes | Total count of cue text replacements applied across all edit operations. |
| `data.outputs.track_id` | string | No | Mux text track ID of the newly created edited captions, distinct from the source parameters.track_id. Present when upload_to_mux is true and the upload succeeds. |
| `data.parameters` | Parameters | Yes |  |
| `data.parameters.asset_id` | string | Yes | The Mux asset ID whose existing text track should be edited. |
| `data.parameters.auto_censor_profanity` | AutoCensorProfanity | No | Optional LLM-driven profanity detection and censorship rules applied to the selected caption track. |
| `data.parameters.replace_existing_tracks` | `replace` or `fail` | No | What to do with the source track. Defaults to `replace`: the source is deleted and the edited track takes its place under the same name, language and closed-captions setting; no other track is touched, and the source is restored if the edited track can't be added. `fail` deletes nothing and adds the edited track alongside the source, so it requires a `track_name` different from the source's. Either way the request is rejected if a track other than the source already has the edited track's name. `replace` requires `upload_to_mux` to be true. |
| `data.parameters.replacements` | array of Replacement | No | Optional static word or phrase replacements applied directly to cue text. |
| `data.parameters.speaker_replacements` | array of SpeakerReplacement | No | Optional replacements for bracketed speaker labels at the start of caption cues. Values omit the surrounding square brackets, and matching spoken text is not changed. |
| `data.parameters.track_id` | string | Yes | Mux text track ID of the source captions. Must identify a ready subtitle track, or the single ready legacy text transcript without subtitle metadata on an audio-only asset. A missing or unready source is rejected. |
| `data.parameters.track_name` | string | No | Name for the edited Mux text track. Defaults to the source track's name. Required and must differ from the source's name when `replace_existing_tracks` is `fail`. Mux requires text track names to be unique on an asset. |
| `data.parameters.upload_to_mux` | boolean | No | Whether to upload the edited VTT back to the Mux asset as a text track. Defaults to true. |
| `data.passthrough` | string | No | Arbitrary string supplied at creation, returned as-is. |
| `data.resources` | Resources | No | Related Mux resources linked to this job. |
| `data.resources.assets` | array of Asset | Yes | Mux assets associated with this job. |
| `data.status` | `pending` or `processing` or `completed` or `errored` or `cancelled` | Yes | Current job status. |
| `data.units_consumed` | number | Yes | Number of Mux AI units consumed by this job. |
| `data.updated_at` | number | Yes | Unix timestamp (seconds) of the job's last state transition (e.g. when it started processing or reached a terminal state). |
| `data.workflow` | `edit-captions` | Yes |  |

## Example

The Mux CLI can't send this event type, so there's no tested example. See [Contract check results](../../reference/contract-findings.md).


## Related

- [robots/jobs endpoints](../../endpoints/mux/robots-jobs.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
