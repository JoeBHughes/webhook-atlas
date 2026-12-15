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
