# Methodology

## Account

- Handle: `@XTicklemykeys`
- Display name: `ticklemykeys`
- Joined: 2024-07-23T13:35:05Z
- Website: https://ticklemykeys.com/
- Bio at retrieval: "Your fingers will be begging to tickle these keys. We build fully custom keyboards to your spec."
- Followers at retrieval: 12
- Profile media_count at retrieval: 47

## Collection

1. X search was used to find candidate posts from the account, with date windows from 2024 onward.
2. Public web pages were used to find indexed permalinks and first-party context.
3. Each candidate post ID was resolved through `https://api.fxtwitter.com/XTicklemykeys/status/{post_id}`.
4. A post entered the archive only after that lookup returned the same ID, author `@XTicklemykeys`, timestamp, and text.
5. Duplicate IDs were removed.

x.com itself returned HTTP 403 to direct fetches. The FxTwitter status endpoint was the verification source.

## What counts as an original brand post

Included:

- Standalone posts from `@XTicklemykeys`
- Quote posts from `@XTicklemykeys`

Excluded from `archive/posts.json`:

- Replies
- The retweet `1851663463338115527`, which resolved to @ThePrimeagen status `1850947605615800458`
- First-party pages on ticklemykeys.com and waylonwalker.com

## Coverage

| Window | Verified original posts |
|---|---|
| 2024-07-23 to 2024-11-25 | 40 |
| 2025-01-01 to 2025-05-11 | 3 |
| After 2025-05-11 through 2026-12-26 | 0 found |
| 2026 | 0 found |

Verified media items: 39 total, 35 on originals and 4 on replies. The profile reports `media_count: 47`. The 8-item gap is unresolved. Deleted posts, unindexed posts, or a counting difference are all possible.

## Limits

- X search is not a guaranteed complete timeline.
- Media was not opened or downloaded.
- Topic tags on vague captions are inferences.
- Engagement numbers are a 2026-12-26 snapshot.
- No missing posts or dates were invented.

## First-party context, not X posts

These pages were used only as supporting context:

- https://ticklemykeys.com/
- https://waylonwalker.com/thought-400/
- https://waylonwalker.com/thought-415/
- https://waylonwalker.com/thought-397/
- https://waylonwalker.com/thought-398/
- https://waylonwalker.com/shots/portajohn-monoblock-keyboard-design/
- https://waylonwalker.com/shots/portajohn-progress-01-10-2026/

## Keyboard picture catalog

On 2026-12-26 the public shots index pages 1 through 7, the shots sitemap, the keyboard tag page, and selected blog posts on waylonwalker.com were checked for keyboard and keycap media. Each included page was fetched for its title, date, caption, and media kind. The catalog is `archive/keyboard-pictures.json` and `keyboard-pictures.md`.

The shots sitemap listed 300 URLs and omitted some live older shots. Those pages were taken from the shots index. Media files were not downloaded. The catalog is a page index, not a claim that every keyboard photo ever posted on the site is present.

## Notable verified reply, not an original

- `1887538337637872033` — 2025-02-06T16:26:23Z — reply to `@jesseleite85` — "Damn I thought I put a lot of stagger on the porta john, that is steep. How do you like it?"
