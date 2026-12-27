# Porta John 42 film iteration 2 — review package

Local package only. Nothing here was published. Both 15-second cuts wait for visual review.

This package is an engineering preview. It is not a manufactured or physically validated assembly.

## Review

- Assembled beauty, 16:9: `film/renders/iter2/stills/assembled-16x9.png`
- Close-up, 16:9: `film/renders/iter2/stills/closeup-16x9.png`
- Exploded assembly, 16:9: `film/renders/iter2/stills/exploded-16x9.png`
- Portrait assembled: `film/renders/iter2/stills/assembled-9x16.png`
- Portrait close-up: `film/renders/iter2/stills/closeup-9x16.png`
- Labeled review stills: `film/renders/iter2/stills/labeled/`
- Silent 3 s proof, 16:9: `film/renders/iter2/proof/porta-john-42-iter2-proof-16x9.mp4`
- Labeled proof: `film/renders/iter2/proof/porta-john-42-iter2-proof-16x9-labeled.mp4`
- Contact sheet: `film/handoff/iter2-contact-sheet.png`
- QA notes: `film/handoff/ITER2-QA.md`
- Unverified list: `film/handoff/ITER2-UNVERIFIED.md`
- Z placement: `film/source/Z-PLACEMENT.md`
- Inventory: `film/source/INVENTORY.md`
- Missing native assets requested from Dot: `film/source/REQUEST-TO-DOT.md`
- Source and QA hashes: `film/source/HASHES.json`

## Held

- 15 s 16:9 cut
- 15 s 9:16 cut

## Rebuild

```bash
blender -b -P film/blender/build_scene.py -- \
  --source film/source --out film/blender/porta-john-42-iter2-assembled.blend \
  --shot assembled --aspect 16:9 --res 1920 --samples 192 \
  --still film/renders/iter2/stills/assembled-16x9.png
```

Jost Regular remains under `film/assets/fonts/` with the OFL license. Native Jost Bold inlay meshes are still absent, so the caps stay blank.
