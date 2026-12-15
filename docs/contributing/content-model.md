---
id: contributing.content-model
title: How the docs are organized
doc_type: contributing
platform: cross-platform
audience:
  - docs-contributor
lifecycle: current
owner: docs-platform
last_verified: 2026-12-15
generated: false
source: "https://github.com/JoeBHughes/webhook-atlas"
related:
  - contributing.add-a-platform
summary: The page types, metadata and links that hold Webhook Atlas together, and which pages people write versus generate.
---

# How the docs are organized

Webhook Atlas has two layers. Scripts generate the reference from each platform's own source code. People write the guides that explain how to use it. A guide never copies a field list from the reference. It links to the reference page by ID, so a spec change updates the reference and every guide that points to it stays correct.

## Page types

| Type | Written by | One page per | Example |
|---|---|---|---|
| `event` | `scripts/build_docs.py` | webhook event type and version | `docs/events/mux/video.asset.ready.md` |
| `endpoint` | `scripts/build_docs.py` | group of API operations | `docs/endpoints/mux/video-assets.md` |
| `asset` | `scripts/build_docs.py` | family of media files | `docs/assets/mux-playback-urls.md` |
| `concept` | a writer | idea that spans platforms | `docs/concepts/webhook-security-models.md` |
| `how-to` | a writer | task, start to finish | `docs/guides/verify-webhook-signatures.md` |
| `error` | a writer | failure people hit | `docs/errors/signature-verification-failures.md` |
| `reference` | a script | report | `docs/reference/contract-findings.md` |

Templates for the written types are in `docs/_templates/`.

## Metadata

Every page starts with front matter that follows `docs/_model/frontmatter.schema.json`. CI rejects a page that's missing a field, uses an unknown value or links to an ID that doesn't exist.

| Field | Why it's there |
|---|---|
| `id` | A stable name other pages link to. It never changes, even when the file moves. |
| `doc_type`, `platform`, `audience` | Filters for search, for the site navigation and for AI retrieval |
| `lifecycle` | `draft` pages stay out of the published index. `deprecated` pages show a warning. |
| `owner` | The team that fixes the page when it breaks |
| `last_verified` | The date someone last checked the page against its source. CI warns after 90 days for written pages. |
| `generated` | `true` means a script writes this page. Edit the script or the data, never the page. |
| `source` | The official page or file the content comes from |
| `related` | IDs of pages a reader needs next. These links power the related-pages lists and `index.json`. |
| `summary` | One sentence for search results, `llms.txt` and link previews |

## Taxonomy

Event IDs follow the platform's own names, so a developer can search for the string they see in a payload:

- Mux: `mux.event.<type>`, such as `mux.event.video.asset.ready`
- Twitch: `twitch.event.<type>@<version>`, such as `twitch.event.channel.follow@2`

Each event links to the endpoints that manage the same object. A Mux asset event links to `video/assets`. A Twitch poll event links to `/helix/polls`. The mapping lives in the extract scripts, so it's reviewed like code.

## Code on the page

Code blocks in written pages come from files in `snippets/`. A comment before the block names the file:

```html
<!-- snippet: snippets/python/verify_mux.py -->
```

To show one function from a file, add `#` and its name: `snippets/python/receiver.py#handle_twitch`.

CI checks that every such block matches its file exactly, and the tests in `tests/` run every snippet file. Code on the page is code that passed.
