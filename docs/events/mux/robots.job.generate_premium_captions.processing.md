---
id: mux.event.robots.job.generate_premium_captions.processing
title: robots.job.generate_premium_captions.processing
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

# robots.job.generate_premium_captions.processing

Mux sends this event about a robots job. The `data` field holds a `WebhookGeneratePremiumCaptionsJobV0` object. The SDK type is `RobotsJobGeneratePremiumCaptionsProcessingWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `robots.job.generate_premium_captions.processing` | Yes | Type for the webhook event |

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
| `data.outputs.auto_language_confidence` | number | No | The transcription model's confidence in its automatic language detection, from 0 to 1. Always 1 when language_code was supplied in the request, since detection is skipped. |
| `data.outputs.detected_language` | string | No | Language code reported by the transcription model. Only a genuine detection when language_code was omitted from the request; when a language_code hint was supplied, detection is skipped and this echoes the requested language. |
| `data.outputs.language_code` | string | Yes | Resolved language code of the generated captions (may differ from the requested code when auto-detected). |
| `data.outputs.replaced_track_id` | string | No |  |
| `data.outputs.replaced_tracks` | array of ReplacedTrack | No | Every track deleted before the new track was created. Present when `replace_existing_tracks` was a deleting policy and at least one track was removed. |
| `data.outputs.temporary_srt_url` | string | No | Temporary pre-signed URL to download the generated SRT file. Expires 7 days after the job completes. |
| `data.outputs.temporary_words_url` | string | No | Temporary pre-signed URL to download the word-level timestamp JSON. Present when include_words is true. Expires 7 days after the job completes. Download and store this file for long-term access. |
| `data.outputs.track_id` | string | No | Mux text track ID of the newly uploaded caption track. Omitted when upload_to_mux is false. |
| `data.parameters` | Parameters | Yes |  |
| `data.parameters.asset_id` | string | Yes | The Mux asset ID of the video to caption. |
| `data.parameters.include_speakers` | boolean | No | When true, speaker labels are identified and added to each caption cue. Useful for interviews, podcasts, and multi-speaker content. |
| `data.parameters.include_words` | boolean | No | When true, word-level timestamps are exported as a JSON file accessible via temporary_words_url in the job outputs. The URL expires 7 days after the job completes. Billed at a higher unit rate. |
| `data.parameters.language_code` | string | No | BCP 47 language code of the audio (e.g. "en", "es"). A best-effort hint that biases transcription toward this language — it is not verified against the audio and does not guarantee the output language. When supplied, language detection is skipped and the captions are labeled with this code. The language will be auto-detected when omitted; existing tracks are then checked against `replace_existing_tracks` after transcription, so a same-language conflict errors the job at track creation instead of being rejected up front, and a deleting policy only applies when the detection is confident. |
| `data.parameters.phrases` | array of string | No | Best-effort list of words or short phrases (proper nouns, product names, jargon) likely to appear in the audio, used to bias recognition toward correct spellings. Does not guarantee exact output. Each phrase may contain at most 49 characters and 5 words, and must not contain the characters <, >, {, }, [, ], or \. |
| `data.parameters.replace_existing` | boolean | No |  |
| `data.parameters.replace_existing_tracks` | `fail` or `replace_all` or `replace_generated` | No | What to do when the asset already has a text track in the same language as, or with the same name as, the new caption track. Defaults to `fail`, which rejects the request before any work is billed. `replace_all` deletes every such track first. `replace_generated` deletes only Mux Video auto-generated tracks and rejects if an uploaded track is in the way. Existing tracks are matched by language ignoring region subtags, and by name ignoring case, in any status. When `language_code` is omitted the detected language is used, and tracks are only deleted when the detection is confident; otherwise the job behaves as `fail`. |
| `data.parameters.track_name` | string | No | Custom name for the uploaded Mux text track. Defaults to "{Language} (Generated)", e.g. "English (Generated)". Mux requires text track names to be unique on an asset. |
| `data.parameters.upload_to_mux` | boolean | No | Whether to upload the generated SRT to the Mux asset as a new text track. Defaults to true. When false, no track is created and `replace_existing_tracks` must be `fail`; the generated SRT remains available via `temporary_srt_url`. |
| `data.passthrough` | string | No | Arbitrary string supplied at creation, returned as-is. |
| `data.resources` | Resources | No | Related Mux resources linked to this job. |
| `data.resources.assets` | array of Asset | Yes | Mux assets associated with this job. |
| `data.status` | `pending` or `processing` or `completed` or `errored` or `cancelled` | Yes | Current job status. |
| `data.units_consumed` | number | Yes | Number of Mux AI units consumed by this job. |
| `data.updated_at` | number | Yes | Unix timestamp (seconds) of the job's last state transition (e.g. when it started processing or reached a terminal state). |
| `data.workflow` | `generate-premium-captions` | Yes |  |

## Example

The Mux CLI can't send this event type, so there's no tested example. See [Contract check results](../../reference/contract-findings.md).


## Related

- [robots/jobs endpoints](../../endpoints/mux/robots-jobs.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
