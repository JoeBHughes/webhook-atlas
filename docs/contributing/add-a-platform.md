---
id: contributing.add-a-platform
title: Add a platform
doc_type: contributing
platform: cross-platform
audience:
  - docs-contributor
  - platform-engineer
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: false
source: "https://github.com/JoeBHughes/webhook-atlas"
related:
  - contributing.content-model
summary: The steps for adding a third webhook platform, from finding its source of truth to passing CI.
---

# Add a platform

Adding a platform means teaching the scripts where its truth lives. You shouldn't write reference pages by hand.

## Step 1: Find the sources of truth

Look for two independent official sources, so the contract check has something to compare:

- A schema: an OpenAPI or AsyncAPI file, or typed models in an official SDK
- Examples: payloads from the platform's CLI, its test fixtures or its docs

If the platform only has one, you can still generate pages, but say so on the platform's event pages, as the Twitch pages do.

## Step 2: Write an extract script

Copy `scripts/extract_twitch.py` or `scripts/extract_mux.py`. Your script writes:

- `data/<platform>/events.json` and `data/<platform>/endpoints.json`
- `data/<platform>/events.schema.json`
- `data/<platform>/examples/`, one file per event type

Record the source repository and commit in each file's `meta`.

## Step 3: Map events to endpoints

Add the mapping from each event to the endpoints that manage the same object. Readers use these links to go from "what happened" to "what can I do about it."

## Step 4: Add signature vectors

Add the platform's signing scheme to `scripts/make_vectors.py`, with at least one valid vector and one tampered body. Then add a verify function in `snippets/python/` and `snippets/node/`.

## Step 5: Generate and check

```bash
python scripts/build_all.py
```

Fix anything CI reports, then open a pull request. The pull request shows the generated pages, so reviewers see exactly what changed.
