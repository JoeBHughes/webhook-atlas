---
id: guide.publish-when-asset-ready
title: Publish a video when its asset is ready
doc_type: how-to
platform: mux
audience:
  - partner-engineer
api_version: v1
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: false
source: "https://github.com/muxinc/mux-node-sdk"
related:
  - mux.event.video.asset.ready
  - mux.endpoints.video.assets
  - mux.assets.playback-urls
  - guide.build-a-webhook-receiver
summary: Upload a video to Mux, wait for the video.asset.ready webhook and build the player URLs from it.
---

# Publish a video when its asset is ready

Mux processes a video after you create an asset. When it finishes, Mux sends `video.asset.ready`. This guide uses that event to publish the video, so you never poll. Mux asks you to track asset status with webhooks, and it rate limits `GET` requests to `/assets`.

The flow:

1. Your app creates an asset with `POST /video/v1/assets`.
2. Mux sends `video.asset.created`, then `video.asset.ready` when the video can play.
3. Your receiver verifies the event, reads the playback ID and publishes the URLs.

## Step 1: Create the asset

With the Mux Node SDK:

```javascript
import Mux from '@mux/mux-node';

const client = new Mux(); // reads MUX_TOKEN_ID and MUX_TOKEN_SECRET

const asset = await client.video.assets.create({
  inputs: [{ url: 'https://storage.googleapis.com/muxdemofiles/mux-video-intro.mp4' }],
  playback_policies: ['public'],
});

console.log(asset.id); // save this with your video record
```

Save `asset.id`. The webhook refers to the asset by this ID in `data.id` and `object.id`.

## Step 2: Receive `video.asset.ready`

Point a Mux webhook at your receiver. The [receiver guide](build-a-webhook-receiver.md) shows a complete server that verifies and queues events. Your queue worker gets the parsed event.

## Step 3: Build the player URLs

<!-- snippet: snippets/python/on_asset_ready.py -->
```python
def playback_urls(event: dict) -> dict:
    """Build the URLs a player needs from a verified video.asset.ready event."""
    if event.get("type") != "video.asset.ready":
        raise ValueError(f"expected video.asset.ready, got {event.get('type')}")
    asset = event["data"]
    public_ids = [p["id"] for p in asset.get("playback_ids", []) if p.get("policy") == "public"]
    if not public_ids:
        # Signed playback IDs need a token. See the Mux docs on signed URLs.
        raise ValueError(f"asset {asset['id']} has no public playback ID")
    pid = public_ids[0]
    return {
        "asset_id": asset["id"],
        "hls": f"https://stream.mux.com/{pid}.m3u8",
        "thumbnail": f"https://image.mux.com/{pid}/thumbnail.jpg",
        "storyboard": f"https://image.mux.com/{pid}/storyboard.vtt",
        "duration_seconds": asset.get("duration"),
        "aspect_ratio": asset.get("aspect_ratio"),
    }
```

For the CLI's example event, this returns:

```json
{
  "asset_id": "…",
  "hls": "https://stream.mux.com/<playback ID>.m3u8",
  "thumbnail": "https://image.mux.com/<playback ID>/thumbnail.jpg",
  "storyboard": "https://image.mux.com/<playback ID>/storyboard.vtt",
  "duration_seconds": 120.5,
  "aspect_ratio": "16:9"
}
```

The hosts come from the Mux Node SDK: `stream.mux.com` for the stream and text tracks, `image.mux.com` for thumbnails and storyboards. See [Mux playback asset URLs](../assets/mux-playback-urls.md) for every file a playback ID gives you.

## Step 4: Handle the other outcomes

| Event | What to do |
|---|---|
| `video.asset.ready` | Publish, as above |
| `video.asset.errored` | Mark the video as failed. The reason is in `data.errors.messages`. |
| `video.asset.deleted` | Unpublish and remove the URLs |
| `video.asset.non_standard_input_detected` | The video still processes. `data.non_standard_input_reasons` says why the input was unusual. |

Events can arrive more than once, so make the publish step safe to repeat. Setting a "published" flag is safe. Sending a "your video is live" email twice isn't.
