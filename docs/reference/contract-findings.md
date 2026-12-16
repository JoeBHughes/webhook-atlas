---
id: reference.contract-findings
title: Contract check results
doc_type: reference
platform: cross-platform
audience:
  - partner-engineer
  - platform-engineer
lifecycle: current
owner: docs-platform
last_verified: 2026-12-16
generated: true
source: https://github.com/muxinc/mux-node-sdk
related:
  - concept.webhook-envelopes
  - contributing.content-model
summary: Where each platform's official CLI examples and official SDK types disagree, and what that means for your code.
---

# Contract check results

Every build compares two official sources for each platform: the example events its CLI sends and the types in its SDK. When they disagree, a partner who tests with one and codes against the other can ship a bug. This page lists every difference the check found, with a reviewer's note on each.

Mux sources: `muxinc/mux-node-sdk` at `608582f` and `muxinc/cli` at `0352a3d`.

## Summary

| Platform | Breaks the SDK type | Fields the SDK doesn't declare | SDK types with no CLI example |
|---|---|---|---|
| Mux | 9 | 161 | 154 |
| Twitch | 0 | 0 | 0 |

The Twitch row is empty by design. Twitch publishes no EventSub schema, so the Twitch pages use the Twitch CLI's Go structs as both the schema and the examples. There's nothing independent to compare.

## Static rendition file size: string or number?

5 findings across 5 event types.

The Mux CLI sends `filesize` as a string, `"30000000"`. The SDK's webhook types declare it as a number. The SDK's own REST type for the same field, in the asset's static renditions, declares it as a string.

Evidence:

- muxinc/mux-node-sdk src/resources/webhooks/webhooks.ts lines 2803 to 2805 (static rendition files on an asset) and 3068 to 3070 (WebhookAssetStaticRendition): `filesize?: number`
- muxinc/mux-node-sdk src/resources/video/assets.ts lines 1439 to 1442: `filesize?: string`
- muxinc/cli src/lib/example-webhooks.ts, exampleStaticRendition: `filesize: '30000000'`

What it means for your code: A typed consumer that trusts the webhook type will treat a string as a number. Code that adds file sizes could concatenate strings instead.

What the docs do about it: Event pages show both types. Partner code should accept either and convert with Number().

Event types: `video.asset.static_rendition.created`, `video.asset.static_rendition.deleted`, `video.asset.static_rendition.errored`, `video.asset.static_rendition.ready`, `video.asset.static_rendition.skipped`

## Simulcast target status after deletion

1 finding across 1 event type.

The Mux CLI sends `data.status: "deleted"` for `video.live_stream.simulcast_target.deleted`. The SDK allows `idle`, `starting`, `broadcasting` or `errored`.

Evidence:

- muxinc/mux-node-sdk src/resources/webhooks/webhooks.ts line 11120, in WebhookSimulcastTarget
- muxinc/cli src/lib/example-webhooks.ts: `exampleSimulcastTarget('deleted', ...)`

What it means for your code: Strict validators built from the SDK reject the CLI's example.

What the docs do about it: Route on `type`.

Event types: `video.live_stream.simulcast_target.deleted`

## Live stream status values

3 findings across 3 event types.

For `video.live_stream.connected`, `recording` and `disconnected`, the Mux CLI sets `data.status` to the event name. The SDK allows only `active`, `idle` or `disabled` for a live stream's status, in both the webhook and REST types. To know a stream connected, read the event type.

Evidence:

- muxinc/mux-node-sdk src/resources/webhooks/webhooks.ts line 9504, in WebhookLiveStream: `status: 'active' | 'idle' | 'disabled'`
- muxinc/mux-node-sdk src/resources/video/live-streams.ts line 537: the same three values
- muxinc/cli src/lib/example-webhooks.ts, getDataForEventType: `exampleLiveStream('connected', ...)`

What it means for your code: Test code built on CLI events may expect status values that the SDK says can't happen. Route on `type`.

What the docs do about it: The receiver guide routes on `type`. Event pages list the SDK's allowed values.

Event types: `video.live_stream.connected`, `video.live_stream.disconnected`, `video.live_stream.recording`

## Warning payload shapes

32 findings across 2 event types.

The SDK types `video.asset.warning` data as `WebhookAssetWarning`, a shorter object than a full asset. The Mux CLI sends a full asset, so 20 of its fields aren't in the SDK type. `video.live_stream.warning` shows the same pattern with 6 fields.

Evidence:

- muxinc/mux-node-sdk src/resources/webhooks/webhooks.ts line 3324: `export interface WebhookAssetWarning`
- muxinc/cli src/lib/example-webhooks.ts: `case 'video.asset.warning': return exampleAsset('ready', objectId)`

What it means for your code: Code written against CLI test events may read asset fields that the SDK type doesn't promise.

What the docs do about it: The warning event pages document the SDK shape and link here.

Event types: `video.asset.warning`, `video.live_stream.warning`

## Envelope fields outside the SDK types

123 findings across 41 event types.

Every Mux CLI example carries `request_id`, `accessor` and `accessor_source`. The SDK's `BaseWebhookEvent` doesn't declare them.

Evidence:

- muxinc/mux-node-sdk src/resources/webhooks/webhooks.ts line 163: `export interface BaseWebhookEvent`
- muxinc/cli src/lib/example-webhooks.ts, generateExampleWebhook

What it means for your code: Low. Extra fields don't break most parsers. Strict schemas built from the SDK would reject them.

What the docs do about it: The envelope concept page mentions them.

## Smaller field gaps

6 findings across 6 event types.

The Mux CLI's upload events include `data.created_at`, its errored text track includes `data.errors`, and its non-standard input example includes `max_channel_layout` on the audio track. The SDK's webhook types for those objects don't declare these fields.

Evidence:

- muxinc/cli src/lib/example-webhooks.ts: exampleUpload, exampleTrack and the non_standard_input_detected case
- muxinc/mux-node-sdk src/resources/webhooks/webhooks.ts: the upload and track data types

What it means for your code: Low. Don't depend on these fields without checking a real event.

What the docs do about it: Listed here. The event pages show the SDK's fields.

Event types: `video.asset.non_standard_input_detected`, `video.asset.track.errored`, `video.upload.asset_created`, `video.upload.cancelled`, `video.upload.created`, `video.upload.errored`

## Event names the CLI can't send

154 findings across 154 event types.

The SDK defines 197 event types. The Mux CLI can send 43 of them. The SDK also defines both `video.asset.static_renditions.*` and `video.asset.static_rendition.*`, and the CLI sends only the singular form.

Evidence:

- muxinc/mux-node-sdk src/resources/webhooks/webhooks.ts, UnwrapWebhookEvent
- muxinc/cli src/lib/example-webhooks.ts, WEBHOOK_EVENT_TYPES

What it means for your code: Partners can't test 154 event types locally with the CLI, including all 143 Mux Robots events.

What the docs do about it: Event pages without a CLI example say so.
