---
id: concept.webhook-security-models
title: How Mux and Twitch sign webhooks
doc_type: concept
platform: cross-platform
audience:
  - partner-engineer
  - platform-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: false
source: "https://dev.twitch.tv/docs/eventsub/handling-webhook-events"
related:
  - guide.verify-webhook-signatures
  - guide.handle-twitch-challenge
  - error.signature-verification-failures
  - concept.webhook-envelopes
summary: Both platforms sign with HMAC-SHA256, but they sign different strings and send the result in different headers.
---

# How Mux and Twitch sign webhooks

Both platforms prove a webhook is genuine the same basic way. They compute an HMAC-SHA256 of the request with a secret only you and they know, and send the result in a header. Your server computes the same HMAC and compares. If the two match, the request came from the platform and nobody changed it on the way.

The details differ, and the details are where integrations break.

| | Mux | Twitch EventSub |
|---|---|---|
| Header | `Mux-Signature` | `Twitch-Eventsub-Message-Signature` |
| Header format | `t=<unix seconds>,v1=<hex>` | `sha256=<hex>` |
| What gets signed | timestamp, then `.`, then the raw body | message ID, then timestamp, then the raw body |
| Where the timestamp comes from | the `t=` part of the signature header | the `Twitch-Eventsub-Message-Timestamp` header, in RFC 3339 format |
| Secret | one per webhook endpoint, shown once when you create it through the API | the `secret` you send when you create each subscription, 10 to 100 ASCII characters |
| Age limit | the Mux SDKs reject events older than 5 minutes | Twitch sets none. This repo's snippets use 10 minutes. |
| Other message types | none | `webhook_callback_verification` and `revocation`, both signed |

## Two rules that hold for both

Use the raw body. Both platforms sign the exact bytes they sent. If your framework parses the JSON and you serialize it again, spacing and key order change, and the signature no longer matches. The test vectors include this case: the same Mux event, re-serialized as compact JSON, fails.

Compare in constant time. Use `hmac.compare_digest` in Python or `crypto.timingSafeEqual` in Node. A plain `==` can leak how many characters matched.

## Sources

- Mux: [Verify webhook signatures](https://www.mux.com/docs/core/verify-webhook-signatures) and the signing code in the Mux CLI, `src/lib/webhook-signing.ts`
- Twitch: [Handling webhook events](https://dev.twitch.tv/docs/eventsub/handling-webhook-events) and the signing code in the Twitch CLI, `internal/events/trigger/forward_event.go`
