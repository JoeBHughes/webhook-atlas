---
id: guide.test-webhooks-locally
title: Test webhooks on your machine
doc_type: how-to
platform: cross-platform
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: false
source: "https://www.mux.com/docs/core/listen-for-webhooks"
related:
  - guide.build-a-webhook-receiver
  - guide.verify-webhook-signatures
  - guide.handle-twitch-challenge
summary: Send signed test events to a local receiver with the official Mux and Twitch CLIs.
---

# Test webhooks on your machine

Both platforms ship a CLI that sends signed events to `localhost`, so you can test your receiver before it's public.

Start the receiver from [Build one receiver for Mux and Twitch](build-a-webhook-receiver.md) first. The commands below assume it's at `http://localhost:8000`.

## Mux

1. Install and sign in to the Mux CLI.
2. Forward your environment's events to the receiver:

   ```bash
   mux webhooks listen --forward-to http://localhost:8000/webhooks/mux
   ```

   The CLI prints a signing secret. Set it as `MUX_WEBHOOK_SECRET` and restart the receiver.

3. In a second terminal, send a synthetic event:

   ```bash
   mux webhooks trigger video.asset.ready --forward-to http://localhost:8000/webhooks/mux
   ```

The CLI can send 43 event types. They're the same payloads as `data/mux/examples/` in this repo. Mux notes that CLI forwarding is for local development only and has no delivery guarantees.

## Twitch

1. Install the Twitch CLI.
2. Send the verification challenge:

   ```bash
   twitch event verify-subscription follow -F http://localhost:8000/webhooks/twitch -s twitch-test-secret-123
   ```

3. Send an event:

   ```bash
   twitch event trigger follow -F http://localhost:8000/webhooks/twitch -s twitch-test-secret-123
   ```

`-F` is the forward address, and `-s` is the secret, which must be 10 to 100 characters. Use the same value as `TWITCH_WEBHOOK_SECRET`. Use `-I` to set the message ID yourself, which helps when you test duplicate handling.

## Without either CLI

`tests/test_receiver.py` signs requests the way both CLIs do and checks every response. It runs in CI and needs no accounts.
