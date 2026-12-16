---
id: concept.what-is-a-webhook
title: What a webhook is and when to use one
doc_type: concept
platform: cross-platform
audience:
  - partner-engineer
  - platform-engineer
  - docs-contributor
lifecycle: current
owner: docs-platform
last_verified: 2026-12-16
generated: false
source: "https://www.mux.com/docs/core/listen-for-webhooks"
related:
  - concept.webhook-security-models
  - concept.webhook-envelopes
  - guide.build-a-webhook-receiver
summary: A plain-language definition of webhooks, with real uses on Mux and Twitch, for engineers and admins alike.
---

# What a webhook is and when to use one

A webhook is a message one service sends to another the moment something happens.

You give a platform like Mux or Twitch a web address that belongs to you. When an event occurs, such as a video finishing processing or a stream going live, the platform sends a short message to that address. Your system reads it and acts.

Think of a doorbell. Without one, you'd walk to the front door every few minutes to check for visitors. With one, you stay put until it rings. Checking over and over is called polling. A webhook is the doorbell.

## Why platforms use them

- Speed. You hear about an event within seconds, not on your next check.
- Cost. Your system doesn't spend calls asking "anything new?" Mux rate limits asset status checks and asks you to use webhooks instead.
- Scale. One platform can tell thousands of partners about their own events without each partner polling.

## Real uses on Mux and Twitch

| When this happens | The platform sends | What your system can do |
|---|---|---|
| A video finishes processing | Mux `video.asset.ready` | Publish the video on your site |
| Processing fails | Mux `video.asset.errored` | Mark the upload as failed and alert support |
| A live stream starts | Mux `video.live_stream.active` or Twitch `stream.online` | Notify followers, or switch a page to "live now" |
| A live stream ends | Mux `video.asset.live_stream_completed` or Twitch `stream.offline` | Publish the recording and update schedules |
| Someone follows a channel | Twitch `channel.follow` | Thank them on screen or update a dashboard |
| Someone subscribes | Twitch `channel.subscribe` | Turn on subscriber perks in your app |
| A user removes your app's access | Twitch `user.authorization.revoke` | Stop using their data and turn off features |

## What can go wrong, and how these docs help

A webhook address is public, so anyone could send it a fake message. Each platform signs its messages with a secret so you can check they're genuine. See [How Mux and Twitch sign webhooks](webhook-security-models.md).

Platforms also resend a message when your system doesn't confirm it in time, so the same event can arrive twice. See [Build one receiver for Mux and Twitch](../guides/build-a-webhook-receiver.md).

## For admins

If your team integrates with a platform through webhooks, three things are worth knowing:

- Someone owns the signing secret. Treat it like a password, and know where it's stored.
- The receiving address has to stay online. If it fails too often, Twitch turns the subscription off, and Mux stops retrying after 24 hours.
- Each platform has a settings page or API that lists your webhooks. Check it when you offboard a vendor or rotate secrets.
