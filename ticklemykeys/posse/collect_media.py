#!/usr/bin/env python3
"""Collect and download TickleMyKeys media from X and waylonwalker.com."""

from __future__ import annotations

import hashlib
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORKSPACE = ROOT.parent
POSTS_JSON = WORKSPACE / "archive" / "posts.json"
CATALOG_JSON = WORKSPACE / "archive" / "keyboard-pictures.json"

MEDIA_DIR = ROOT / "media"
POSTS_DIR = ROOT / "posts"
RAW_DIR = ROOT / "raw"
CATALOG_OUT = ROOT / "catalog.json"
DROPPER_UPLOADS = ROOT / "dropper-uploads.json"

UA = "Mozilla/5.0 (compatible; TickleMyKeysPOSSE/1.0; +https://ticklemykeys.com/)"
TIMEOUT = 60
RETRIES = 3

REPLY_IDS = [
    "1840163188169416988",
    "1840161466940276741",
    "1840160958934597652",
    "1840144342285009161",
]

EXTRA_PAGES = [
    "https://waylonwalker.com/a-gaming-keyboard/",
    "https://waylonwalker.com/keycap-cut-away/",
    "https://waylonwalker.com/knock-and-sweep/",
    "https://waylonwalker.com/new-caps-for-porta-john/",
]

SKIP_PAGE_RE = re.compile(
    r"hollow-knight|keeb-run|pytest-capsys|portal-platformer|keyboard-driven-vscode|"
    r"corner-clamp|thought-1028|my-mechanical-keyboards",
    re.I,
)

DROPPER_RE = re.compile(
    r"https?://dropper\.waylonwalker\.com/(?:api/)?file/"
    r"([0-9a-fA-F-]+\.(?:webp|jpg|jpeg|png|gif|mp4|webm|mov))",
    re.I,
)

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n?", re.S)


def fetch(url: str, binary: bool = False):
    last_error = None
    for attempt in range(1, RETRIES + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
                data = response.read()
                info = {
                    "url": response.geturl(),
                    "status": response.status,
                    "content_type": response.headers.get("Content-Type", ""),
                    "bytes": len(data),
                }
                return (data if binary else data.decode("utf-8", "replace")), info
        except Exception as exc:  # noqa: BLE001
            last_error = exc
            time.sleep(0.6 * attempt)
    raise RuntimeError(f"failed to fetch {url}: {last_error}")


def slugify(value: str) -> str:
    value = urllib.parse.unquote(value).strip().strip("/")
    value = value.replace("/", "-")
    value = re.sub(r"[^A-Za-z0-9._+-]+", "-", value)
    return value.strip("-") or "item"


def page_md_url(page_url: str) -> str:
    parsed = urllib.parse.urlparse(page_url)
    path = parsed.path.rstrip("/")
    return f"{parsed.scheme}://{parsed.netloc}{path}.md"


def parse_frontmatter(markdown: str) -> dict:
    match = FRONTMATTER_RE.match(markdown)
    if not match:
        return {}
    data = {}
    current_list = None
    for raw_line in match.group(1).splitlines():
        line = raw_line.rstrip()
        if not line:
            continue
        if line.startswith("  - ") and current_list is not None:
            data[current_list].append(line[4:].strip().strip('"'))
            continue
        current_list = None
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value == "":
            data[key] = []
            current_list = key
        else:
            data[key] = value.strip('"')
    return data


def extract_dropper_files(text: str) -> list[dict]:
    found = []
    seen = set()
    for match in DROPPER_RE.finditer(text):
        filename = match.group(1)
        key = filename.lower()
        if key in seen:
            continue
        seen.add(key)
        found.append(
            {
                "filename": filename,
                "url": f"https://dropper.waylonwalker.com/file/{filename}",
                "kind": "video" if filename.lower().endswith((".mp4", ".webm", ".mov")) else "photo",
            }
        )
    video_ids = {item["filename"].rsplit(".", 1)[0].lower() for item in found if item["kind"] == "video"}
    cleaned = []
    for item in found:
        stem, ext = item["filename"].rsplit(".", 1)
        if item["kind"] == "photo" and stem.lower() in video_ids and ext.lower() == "webp":
            continue
        cleaned.append(item)
    return cleaned


def best_video_url(media_item: dict) -> str:
    candidates = []
    for key in ("formats", "variants"):
        for variant in media_item.get(key) or []:
            url = variant.get("url") or ""
            container = (variant.get("container") or "").lower()
            content_type = (variant.get("content_type") or "").lower()
            if url.endswith(".m3u8") or "mpegurl" in content_type or container == "m3u8":
                continue
            if ".mp4" in url or container == "mp4" or "mp4" in content_type:
                bitrate = variant.get("bitrate") or 0
                candidates.append((bitrate, url))
    if candidates:
        candidates.sort()
        return candidates[-1][1]
    return media_item["url"]


def twitter_media_items(tweet: dict) -> list[dict]:
    media = tweet.get("media") or {}
    items = []
    for index, item in enumerate(media.get("all") or [], start=1):
        kind = item.get("type") or "photo"
        if kind == "video" or kind == "gif":
            url = best_video_url(item)
            ext = ".mp4"
            items.append(
                {
                    "index": index,
                    "id": item.get("id"),
                    "kind": "video" if kind == "video" else "gif",
                    "url": url,
                    "thumbnail_url": item.get("thumbnail_url"),
                    "width": item.get("width"),
                    "height": item.get("height"),
                    "duration": item.get("duration"),
                    "filename": f"{index:02d}{ext}",
                }
            )
        else:
            url = item.get("url") or ""
            parsed = urllib.parse.urlparse(url)
            ext = Path(parsed.path).suffix or ".jpg"
            items.append(
                {
                    "index": index,
                    "id": item.get("id"),
                    "kind": "photo",
                    "url": url,
                    "width": item.get("width"),
                    "height": item.get("height"),
                    "filename": f"{index:02d}{ext}",
                }
            )
    return items


def download_file(url: str, dest: Path) -> dict:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 0:
        data = dest.read_bytes()
        return {
            "path": str(dest.relative_to(ROOT)),
            "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "skipped_existing": True,
        }
    data, info = fetch(url, binary=True)
    if not data:
        raise RuntimeError(f"empty download: {url}")
    tmp = dest.with_suffix(dest.suffix + ".part")
    tmp.write_bytes(data)
    tmp.replace(dest)
    return {
        "path": str(dest.relative_to(ROOT)),
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "content_type": info.get("content_type"),
        "final_url": info.get("url"),
        "skipped_existing": False,
    }


def sniff_ok(path: Path) -> bool:
    header = path.read_bytes()[:16]
    suffix = path.suffix.lower()
    if suffix in {".jpg", ".jpeg"}:
        return header.startswith(b"\xff\xd8")
    if suffix == ".png":
        return header.startswith(b"\x89PNG")
    if suffix == ".gif":
        return header.startswith(b"GIF8")
    if suffix == ".webp":
        return header.startswith(b"RIFF") and b"WEBP" in path.read_bytes()[:16]
    if suffix in {".mp4", ".mov"}:
        blob = path.read_bytes()[:32]
        return b"ftyp" in blob
    if suffix == ".webm":
        return header.startswith(b"\x1a\x45\xdf\xa3")
    return path.stat().st_size > 0


def load_waylon_pages() -> list[dict]:
    catalog = json.loads(CATALOG_JSON.read_text())
    pages = []
    seen = set()
    for item in catalog["items"]:
        url = item["url"]
        if url in seen or SKIP_PAGE_RE.search(url):
            continue
        seen.add(url)
        pages.append(item)
    for url in EXTRA_PAGES:
        if url in seen or SKIP_PAGE_RE.search(url):
            continue
        seen.add(url)
        pages.append({"url": url, "page_kind": "blog"})
    return pages


def collect_twitter() -> list[dict]:
    archive = json.loads(POSTS_JSON.read_text())
    posts = []
    for post in archive["posts"]:
        posts.append(
            {
                "post_id": post["post_id"],
                "permalink": post["permalink"],
                "post_kind": post.get("post_kind") or "original",
                "topic_tag": post.get("topic_tag"),
            }
        )
    known = {post["post_id"] for post in posts}
    for post_id in REPLY_IDS:
        if post_id not in known:
            posts.append(
                {
                    "post_id": post_id,
                    "permalink": f"https://x.com/XTicklemykeys/status/{post_id}",
                    "post_kind": "reply",
                    "topic_tag": "reply-media",
                }
            )
    collected = []
    raw_dir = RAW_DIR / "twitter"
    raw_dir.mkdir(parents=True, exist_ok=True)
    for post in posts:
        api = f"https://api.fxtwitter.com/XTicklemykeys/status/{post['post_id']}"
        body, _info = fetch(api)
        payload = json.loads(body)
        (raw_dir / f"{post['post_id']}.json").write_text(json.dumps(payload, indent=2) + "\n")
        tweet = payload.get("tweet") or {}
        author = ((tweet.get("author") or {}).get("screen_name") or "")
        if author.lower() != "xticklemykeys":
            raise RuntimeError(f"unexpected author for {post['post_id']}: {author}")
        media_items = twitter_media_items(tweet)
        collected.append(
            {
                "source": "twitter",
                "post_id": post["post_id"],
                "permalink": tweet.get("url") or post["permalink"],
                "posted_at": tweet.get("created_at"),
                "posted_timestamp": tweet.get("created_timestamp"),
                "text": tweet.get("text") or "",
                "post_kind": post["post_kind"],
                "topic_tag": post.get("topic_tag"),
                "replying_to": tweet.get("replying_to"),
                "media": media_items,
            }
        )
        time.sleep(0.15)
    return collected


def collect_waylon() -> list[dict]:
    pages = load_waylon_pages()
    collected = []
    raw_dir = RAW_DIR / "waylonwalker"
    raw_dir.mkdir(parents=True, exist_ok=True)
    for page in pages:
        url = page["url"]
        md_url = page_md_url(url)
        markdown = ""
        try:
            markdown, _info = fetch(md_url)
        except Exception:
            html, _info = fetch(url)
            markdown = html
        slug = slugify(urllib.parse.urlparse(url).path)
        (raw_dir / f"{slug}.md").write_text(markdown)
        meta = parse_frontmatter(markdown) if markdown.startswith("---") else {}
        media_items = extract_dropper_files(markdown)
        if not media_items:
            html, _info = fetch(url)
            media_items = extract_dropper_files(html)
        numbered = []
        for index, item in enumerate(media_items, start=1):
            ext = Path(item["filename"]).suffix.lower()
            numbered.append(
                {
                    "index": index,
                    "kind": item["kind"],
                    "url": item["url"],
                    "source_filename": item["filename"],
                    "filename": f"{index:02d}-{item['filename']}",
                    "ext": ext,
                }
            )
        collected.append(
            {
                "source": "waylonwalker",
                "url": url,
                "page_kind": page.get("page_kind") or meta.get("template") or "page",
                "posted_on": page.get("posted_on") or meta.get("date"),
                "title": page.get("title") or meta.get("title") or slug,
                "caption": page.get("caption") or meta.get("description") or "",
                "alt_text": page.get("alt_text") or "",
                "subject": page.get("subject"),
                "tags": meta.get("tags") or [],
                "slug": slug,
                "markdown": markdown if markdown.startswith("---") else "",
                "media": numbered,
            }
        )
        time.sleep(0.1)
    return collected


def attach_dropper_urls(twitter_entries: list[dict], waylon_entries: list[dict]) -> None:
    uploads = {}
    if DROPPER_UPLOADS.exists():
        uploads = json.loads(DROPPER_UPLOADS.read_text()).get("uploads", {})
    for entry in twitter_entries:
        for media in entry["media"]:
            sha = (media.get("download") or {}).get("sha256")
            record = uploads.get(sha) if sha else None
            if not record:
                continue
            media["dropper_url"] = record["url"]
            media["dropper_view_url"] = record.get("view_url")
            media["dropper_filename"] = record.get("filename")
            media["dropper_content_type"] = record.get("content_type")
    for entry in waylon_entries:
        for media in entry["media"]:
            media["dropper_url"] = media["url"]


def write_twitter_post(entry: dict) -> None:
    date = ""
    if entry.get("posted_timestamp"):
        date = datetime.fromtimestamp(entry["posted_timestamp"], tz=timezone.utc).strftime("%Y-%m-%d")
    filename = f"{date}-{entry['post_id']}.md" if date else f"{entry['post_id']}.md"
    lines = [
        "---",
        f'title: "{(entry["text"] or entry["post_id"]).splitlines()[0].replace(chr(34), chr(39))}"',
        f"date: {date}",
        "source: twitter",
        f"post_kind: {entry['post_kind']}",
        "syndication:",
        f"  - {entry['permalink']}",
        "---",
        "",
        entry["text"].rstrip(),
        "",
    ]
    for media in entry["media"]:
        rel = media.get("dropper_url") or f"../../media/twitter/{entry['post_id']}/{media['filename']}"
        if media["kind"] == "photo":
            lines.append(f"![]({rel})")
        else:
            lines.append(f'<video controls src="{rel}"></video>')
        lines.append("")
    out = POSTS_DIR / "twitter" / filename
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines).rstrip() + "\n")
    entry["posse_post"] = str(out.relative_to(ROOT))


def write_waylon_post(entry: dict) -> None:
    markdown = entry.get("markdown") or ""
    if markdown:
        body = markdown.replace("https://dropper.wayl.one/", "https://dropper.waylonwalker.com/")
    else:
        lines = [
            "---",
            f'title: "{str(entry["title"]).replace(chr(34), chr(39))}"',
            f"date: {entry.get('posted_on') or ''}",
            "source: waylonwalker",
            "syndication:",
            f"  - {entry['url']}",
            "---",
            "",
            entry.get("caption") or "",
            "",
        ]
        for media in entry["media"]:
            rel = media.get("dropper_url") or media["url"]
            if media["kind"] == "photo":
                lines.append(f"![]({rel})")
            else:
                lines.append(f'<video controls src="{rel}"></video>')
            lines.append("")
        body = "\n".join(lines)
    if "syndication:" not in body:
        if body.startswith("---\n"):
            body = body.replace("---\n", f"---\nsource: waylonwalker\nsyndication:\n  - {entry['url']}\n", 1)
        else:
            body = (
                "---\n"
                "source: waylonwalker\n"
                "syndication:\n"
                f"  - {entry['url']}\n"
                "---\n\n"
                + body
            )
    out = POSTS_DIR / "waylonwalker" / f"{entry['slug']}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(body if body.endswith("\n") else body + "\n")
    entry["posse_post"] = str(out.relative_to(ROOT))
    entry.pop("markdown", None)


def download_all(twitter_entries: list[dict], waylon_entries: list[dict]) -> list[dict]:
    jobs = []
    for entry in twitter_entries:
        for media in entry["media"]:
            dest = MEDIA_DIR / "twitter" / entry["post_id"] / media["filename"]
            jobs.append(("twitter", entry["post_id"], media, dest, media["url"]))
            if media.get("thumbnail_url"):
                thumb_name = f"{media['index']:02d}-thumb.jpg"
                thumb_dest = MEDIA_DIR / "twitter" / entry["post_id"] / thumb_name
                media["thumbnail_filename"] = thumb_name
                jobs.append(("twitter-thumb", entry["post_id"], media, thumb_dest, media["thumbnail_url"]))
    for entry in waylon_entries:
        for media in entry["media"]:
            dest = MEDIA_DIR / "waylonwalker" / entry["slug"] / media["filename"]
            jobs.append(("waylonwalker", entry["slug"], media, dest, media["url"]))

    failures = []
    with ThreadPoolExecutor(max_workers=6) as pool:
        future_map = {
            pool.submit(download_file, url, dest): (kind, owner, media, dest, url)
            for kind, owner, media, dest, url in jobs
        }
        for future in as_completed(future_map):
            kind, owner, media, dest, url = future_map[future]
            try:
                result = future.result()
                if kind == "twitter-thumb":
                    media["thumbnail_download"] = result
                else:
                    media["download"] = result
                    media["local_path"] = result["path"]
                if not sniff_ok(dest):
                    failures.append({"url": url, "path": str(dest), "error": "file header did not match extension"})
            except Exception as exc:  # noqa: BLE001
                failures.append({"url": url, "path": str(dest), "error": str(exc)})
    return failures


def main() -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    print("Collecting Twitter posts...")
    twitter_entries = collect_twitter()
    print(f"  {len(twitter_entries)} posts, {sum(len(e['media']) for e in twitter_entries)} media items")
    print("Collecting waylonwalker.com pages...")
    waylon_entries = collect_waylon()
    print(f"  {len(waylon_entries)} pages, {sum(len(e['media']) for e in waylon_entries)} media items")

    missing_media_pages = [e["url"] for e in waylon_entries if not e["media"]]
    if missing_media_pages:
        print("Pages with no extracted media:")
        for url in missing_media_pages:
            print(" ", url)

    print("Downloading media...")
    failures = download_all(twitter_entries, waylon_entries)
    attach_dropper_urls(twitter_entries, waylon_entries)

    print("Writing POSSE posts...")
    for entry in twitter_entries:
        write_twitter_post(entry)
    for entry in waylon_entries:
        write_waylon_post(entry)

    twitter_files = list((MEDIA_DIR / "twitter").rglob("*")) if (MEDIA_DIR / "twitter").exists() else []
    waylon_files = list((MEDIA_DIR / "waylonwalker").rglob("*")) if (MEDIA_DIR / "waylonwalker").exists() else []
    twitter_files = [p for p in twitter_files if p.is_file()]
    waylon_files = [p for p in waylon_files if p.is_file()]

    catalog = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "purpose": "POSSE media archive for TickleMyKeys",
        "sources": {
            "twitter": "https://x.com/XTicklemykeys",
            "waylonwalker": "https://waylonwalker.com",
        },
        "counts": {
            "twitter_posts": len(twitter_entries),
            "twitter_media_items": sum(len(e["media"]) for e in twitter_entries),
            "twitter_files": len(twitter_files),
            "waylonwalker_pages": len(waylon_entries),
            "waylonwalker_media_items": sum(len(e["media"]) for e in waylon_entries),
            "waylonwalker_files": len(waylon_files),
            "download_failures": len(failures),
        },
        "twitter": twitter_entries,
        "waylonwalker": waylon_entries,
        "failures": failures,
        "pages_without_media": missing_media_pages,
    }
    CATALOG_OUT.write_text(json.dumps(catalog, indent=2) + "\n")
    print(json.dumps(catalog["counts"], indent=2))
    if failures:
        print("FAILURES:")
        for item in failures:
            print(" ", item)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
