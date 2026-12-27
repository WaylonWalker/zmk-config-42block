# TickleMyKeys X archive

This directory holds a review archive of public original posts from [@XTicklemykeys](https://x.com/XTicklemykeys), plus a URL catalog of keyboard pictures on [waylonwalker.com](https://waylonwalker.com).

The archive is for review. Nothing in this directory was published, replied to, followed, or sent as a DM.

Local media for a POSSE blog lives in `posse/`. Posts there link Dropper URLs. See `posse/README.md` and `posse/inventory.json`.

## Files

- `archive/posts.json` — 43 verified original posts, deduplicated by post ID
- `archive/keyboard-pictures.json` — 61 public waylonwalker.com pages that show keyboard or keycap media
- `keyboard-pictures.md` — the same catalog in readable form
- `research.md` — theme notes, best posts, and follow-up ideas
- `methodology.md` — sources, coverage limits, and what was excluded
- `posse/` — downloaded media, POSSE Markdown posts, `catalog.json`, and `inventory.json`

## How to read the archive

Each post in `archive/posts.json` has:

- `post_id`
- `permalink`
- `posted_at` (UTC)
- `original_text`
- `media_type`
- `engagement` as retrieved on 2026-12-26
- `topic_tag`

Quote posts also include `quoted_post`. Topic tags on short captions are inferences from the post text and nearby posts.

## Status

43 original posts were verified. Search found no original posts after 2025-05-11. The profile `media_count` of 47 does not match the 39 verified media items, so the set is the verified archive, not a guaranteed complete timeline. Those 39 media items, plus the matching waylonwalker.com files, are downloaded under `posse/media/`.
