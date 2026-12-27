# QA notes

Checked 2026-12-26 against the live gallery stills and the CAD meshes used for the film.

## Cuts

| File | Size | Frames | Duration | Audio |
|---|---|---|---|---|
| `film/renders/cuts/porta-john-42-16x9.mp4` | 1280×720 | 360 | 15.000 s | none |
| `film/renders/cuts/porta-john-42-9x16.mp4` | 720×1280 | 360 | 15.000 s | none |
| `film/renders/proof/porta-john-42-proof-16x9.mp4` | 1280×720 | 72 | 3.000 s | none |

Both 15 s cuts are H.264, 24 fps, video only.

## Geometry against source

- Left, right, and center STL hashes match the live `joined42/manifest.json`.
- Assembled silhouette, palm-rest outline, three-part seams, empty switch pockets, and the center front opening match the gallery iso and top stills.
- Gallery cyan/orange is documentation false-color. The film uses graphite sides and a cream center from the brief.
- No keycaps, screws, wiring, or installed power hardware appear in the film.
- The 7–11 s beat uses the native left/center/right explode. Underside geometry was rendered as lookdev and compared with `bottom.png`. It is not in the cut.
- Live gallery stills changed only the caption source id. Product drawing pixels match the stills used at download.

## Titles

Exact Jost overlay from t ≥ 11 s:

- Tickle My Keys
- Porta John
- In development

Titles are absent at 10.90 s and present at 11.00 s on both cuts. Type sits in the upper safe area.

## Contact sheet

`film/renders/qa/contact-sheet.png` and `film/handoff/contact-sheet.png`.

## Limits seen in the frames

- 9:16 keeps the full board in frame. The wide keyboard leaves empty table and backdrop above and below.
- Print-layer texture is a shader aid. No physical print photo was available.
- End card is a held still, not a second camera move.
- Hard cut from exploded lowers to the assembled hero at 11 s.
