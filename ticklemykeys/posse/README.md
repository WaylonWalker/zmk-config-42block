# TickleMyKeys POSSE media archive

This directory holds TickleMyKeys media from [@XTicklemykeys](https://x.com/XTicklemykeys) and [waylonwalker.com](https://waylonwalker.com). Each post is ready to publish on your own site, with the original URL kept as the syndication link and media served from Dropper.

Nothing here was posted to X or published as a blog. Twitter media was uploaded to Dropper so the posts can use stable file URLs.

## Layout

- `inventory.json` — post and media index with Dropper URLs
- `catalog.json` — full collection catalog, including local download metadata
- `dropper-uploads.json` — sha256 map of Twitter files uploaded to Dropper
- `posts/twitter/` — one Markdown file per collected X post
- `posts/waylonwalker/` — one Markdown file per collected site page
- `media/twitter/<post_id>/` — original photos, highest available MP4, and video stills
- `media/waylonwalker/<slug>/` — original Dropper files from each page
- `raw/` — source JSON and Markdown used for the download
- `collect_media.py` — collector and downloader

## Counts

Collected on 2026-12-26.

| Source | Posts or pages | Media items | Files |
|---|---|---|---|
| X `@XTicklemykeys` | 47 | 39 | 45 |
| waylonwalker.com | 62 | 76 | 76 |

X posts include 43 verified originals and 4 replies that contain photos. 36 of those posts have media. The 45 X files are 33 photos, 6 videos, and 6 video stills.

waylonwalker.com pages include the earlier keyboard picture catalog, plus [A Gaming Keyboard](https://waylonwalker.com/a-gaming-keyboard/). 71 of the 76 site files are unique. Some pages reuse the same Dropper file.

The X profile reported `media_count: 47`. This archive has 39 verified media items. The remaining 8 items were not found in search or in the verified post set.

## How to use a post

Open a file under `posts/`. Media already points at Dropper.

Twitter example: `posts/twitter/2024-10-19-1847666486246015000.md`

Site example: `posts/waylonwalker/shots-portajohn-monoblock-keyboard-design.md`

Each file keeps:

- the original caption or page text
- a `syndication` URL for the live post
- Dropper image or video URLs

`inventory.json` lists every post with its Dropper media URLs. waylonwalker.com files were already on Dropper. The 39 Twitter media items map to 37 unique files because two pairs of posts share identical bytes.

## Refresh

```bash
python3 posse/collect_media.py
```

The script skips files that already exist and are non-empty. Delete a file first if you want it downloaded again.

## Limits

- X search is not a complete timeline.
- Site thought posts that embed X cards were used as context. The original X files came from the X posts themselves.
- Hollow Knight gameplay shots and unrelated keyboard-tag pages were left out.
- Corne and other personal keyboard pages from the earlier catalog are included because they were already in that keyboard picture set.
