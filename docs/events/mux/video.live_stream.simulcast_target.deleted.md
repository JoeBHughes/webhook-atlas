---
id: mux.event.video.live_stream.simulcast_target.deleted
title: video.live_stream.simulcast_target.deleted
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
  - mux.endpoints.video.live-streams
  - guide.verify-webhook-signatures
  - concept.webhook-envelopes
summary: Mux webhook event about a simulcast target.
---

# video.live_stream.simulcast_target.deleted

Mux sends this event about a simulcast target. The `data` field holds a `WebhookSimulcastTarget` object. The SDK type is `VideoLiveStreamSimulcastTargetDeletedWebhookEvent`.

## Envelope

Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).

| Field | Type | Required | Description |
|---|---|---|---|
| `attempts` | array of Attempt | Yes | Attempts for sending out the webhook event |
| `created_at` | string | Yes | Time the event was created |
| `environment` | Environment | Yes |  |
| `id` | string | Yes | Unique identifier for the event |
| `object` | Object | Yes |  |
| `type` | `video.live_stream.simulcast_target.deleted` | Yes | Type for the webhook event |

## Payload: `data`

| Field | Type | Required | Description |
|---|---|---|---|
| `data.error_severity` | `normal` or `fatal` | No | The severity of the error encountered by the simulcast target. This field is only set when the simulcast target is in the `errored` status. See the values of severities below and their descriptions.  - `normal`: The simulcast target encountered an error either while attempting to   connect to the third party live streaming service, or mid-broadcasting. A   simulcast may transition back into the broadcasting state if a connection with   the service can be re-established. - `fatal`: The simulcast target is incompatible with the current input to the   parent live stream. No further attempts to this simulcast target will be made   for the current live stream asset. |
| `data.id` | string | Yes | ID of the Simulcast Target |
| `data.live_stream_id` | string | No | Unique identifier for the Live Stream. Max 255 characters. |
| `data.passthrough` | string | No | Arbitrary user-supplied metadata set when creating a simulcast target. |
| `data.status` | `idle` or `starting` or `broadcasting` or `errored` | Yes | The current status of the simulcast target. See Statuses below for detailed description.  - `idle`: Default status. When the parent live stream is in disconnected status,   simulcast targets will be idle state. - `starting`: The simulcast target transitions into this state when the parent   live stream transition into connected state. - `broadcasting`: The simulcast target has successfully connected to the third   party live streaming service and is pushing video to that service. - `errored`: The simulcast target encountered an error either while attempting   to connect to the third party live streaming service, or mid-broadcasting.   When a simulcast target has this status it will have an `error_severity` field   with more details about the error. |
| `data.stream_key` | string | No | Stream Key represents a stream identifier on the third party live streaming service to send the parent live stream to. Only used for RTMP(s) simulcast destinations. |
| `data.url` | string | Yes | The RTMP(s) or SRT endpoint for a simulcast destination.  - For RTMP(s) destinations, this should include the application name for the   third party live streaming service, for example:   `rtmp://live.example.com/app`. - For SRT destinations, this should be a fully formed SRT connection string, for   example:   `srt://srt-live.example.com:1234?streamid={stream_key}&passphrase={srt_passphrase}`.  Note: SRT simulcast targets can only be used when an source is connected over SRT. |

## Example

This example is the payload the Mux CLI sends for `mux webhooks trigger`, with fixed IDs. See `data/mux/examples/`.

```json
{
  "type": "video.live_stream.simulcast_target.deleted",
  "id": "12987a52-0000-4000-8000-000000000000",
  "created_at": "2026-12-15T00:00:00.000000Z",
  "object": {
    "type": "simulcast-target",
    "id": "5e2d49f6982b07576041fa"
  },
  "environment": {
    "name": "Development",
    "id": "env-example"
  },
  "data": {
    "id": "5e2d49f6982b07576041fa",
    "status": "deleted",
    "url": "rtmp://live.example.com/app",
    "stream_key": "6abf91149424c21aa71a36",
    "passthrough": ""
  },
  "request_id": null,
  "attempts": [],
  "accessor": null,
  "accessor_source": null
}
```

## Differences between official sources

The contract check found these differences between the platform's CLI example and its SDK type. See [Contract check results](../../reference/contract-findings.md).

| Kind | Field | Detail |
|---|---|---|
| schema_error | `data/status` | 'deleted' is not one of ['idle', 'starting', 'broadcasting', 'errored'] |
| undeclared_field | `request_id` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `accessor` | The example sends this field, but the SDK type doesn't declare it. |
| undeclared_field | `accessor_source` | The example sends this field, but the SDK type doesn't declare it. |

## Related

- [video/live-streams endpoints](../../endpoints/mux/video-live-streams.md)
- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)
