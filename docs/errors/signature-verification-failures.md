---
id: error.signature-verification-failures
title: Signature verification failures
doc_type: error
platform: cross-platform
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: false
source: "https://dev.twitch.tv/docs/eventsub/handling-webhook-events"
related:
  - guide.verify-webhook-signatures
  - concept.webhook-security-models
summary: Why a genuine Mux or Twitch webhook can fail your signature check, and how to fix each cause.
---

# Signature verification failures

If genuine events fail your signature check, work down this table. Each row has a matching test vector in `tests/vectors.json`.

| Symptom | Platform | Cause | Fix |
|---|---|---|---|
| Every event fails | Both | The body was parsed and serialized again before hashing | Hash the raw bytes. See Step 1 of [Verify a webhook signature](../guides/verify-webhook-signatures.md). |
| Every event fails | Both | The wrong secret | Mux: each webhook endpoint has its own secret. Twitch: each subscription has the secret you sent when you created it. |
| Every event fails | Mux | Hashing the body alone | Sign the timestamp, then `.`, then the body |
| Every event fails | Twitch | Hashing the body alone, or the parts in the wrong order | Sign the message ID, then the timestamp, then the body |
| Every event fails | Twitch | Comparing your hex to the header, which starts with `sha256=` | Add the prefix before comparing |
| Some events fail | Twitch | The timestamp was parsed and formatted again before hashing, which drops trailing zeros | Use the header value exactly as sent |
| Events fail after a deploy | Both | A framework upgrade turned on body parsing for the route | Check the raw body again |
| Events fail with an age error | Both | The server clock is off | Sync the clock with NTP. The Mux SDKs allow 5 minutes. |
| Headers not found | Both | The framework lowercased header names | Match header names without regard to case |
| Verification passes but you act twice | Both | Duplicates are expected | Skip IDs you've already handled. See [Build one receiver](../guides/build-a-webhook-receiver.md). |
