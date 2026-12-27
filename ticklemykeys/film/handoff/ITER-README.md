# Porta John 42 film iteration — review package

Local package only. Nothing here was published. Both 15-second cuts wait for visual review.

This iteration keeps the verified CAD geometry and Jost type from the first film. It is an engineering preview, not a manufactured or physically validated assembly.

## Review

- Assembled beauty, 16:9: `film/renders/iter/stills/assembled-16x9.png`
- Close-up, 16:9: `film/renders/iter/stills/closeup-16x9.png`
- Exploded assembly, 16:9: `film/renders/iter/stills/exploded-16x9.png`
- Portrait assembled: `film/renders/iter/stills/assembled-9x16.png`
- Portrait close-up: `film/renders/iter/stills/closeup-9x16.png`
- Silent 3 s proof, 16:9: `film/renders/iter/proof/porta-john-42-iter-proof-16x9.mp4`
- Contact sheet: `film/handoff/iter-contact-sheet.png`
- QA notes: `film/handoff/ITER-QA.md`
- Unverified list: `film/handoff/ITER-UNVERIFIED.md`
- Inventory: `film/source/INVENTORY.md`
- Missing native assets requested from Dot: `film/source/REQUEST-TO-DOT.md`
- Source and QA hashes: `film/source/HASHES.json`

## Held

- 15 s 16:9 cut
- 15 s 9:16 cut

The end-shot scene already keys a smooth reassembly before the later hero. Jost title sizes in `film/blender/assemble_film.sh` were increased for that later cut. Neither cut has been rendered.

## Rebuild

```bash
blender -b -P film/blender/build_scene.py -- \
  --source film/source --out film/blender/porta-john-42-iter-assembled.blend \
  --shot assembled --aspect 16:9 --res 1920 --samples 96 \
  --still film/renders/iter/stills/assembled-16x9.png
```

Jost Regular remains under `film/assets/fonts/` with the OFL license.
