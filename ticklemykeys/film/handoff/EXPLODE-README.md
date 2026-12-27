# Porta John 42 exploded-view film

Local package only. Nothing here was published.

This is an engineering preview. It is not a manufactured or physically validated assembly.

## Review

- Silent 3 s proof, 16:9: `film/renders/explodevid/proof/porta-john-42-explodevid-proof-16x9.mp4`
- Labeled proof: `film/renders/explodevid/proof/porta-john-42-explodevid-proof-16x9-labeled.mp4`
- Full 10 s exploded video, 16:9: `film/renders/explodevid/porta-john-42-explodevid-16x9.mp4`
- Labeled full video: `film/renders/explodevid/porta-john-42-explodevid-16x9-labeled.mp4`
- Lookdev stills: `film/renders/explodevid/lookdev/`
- Contact sheet: `film/handoff/explodevid-contact-sheet.png`
- Craft notes: `film/handoff/EXPLODE-CRAFT.md`
- Storyboard: `film/handoff/EXPLODE-STORYBOARD.md`
- Unverified list: `film/handoff/EXPLODE-UNVERIFIED.md`

Both clips are 1280×720, 24 fps, silent. Proof is 72 frames / 3.000 s. Full clip is 240 frames / 10.000 s.

## Hashes

- `build_scene.py` `ad19c2b1e4aee9537339a27022360e59b2a254eb3015a2e1b715fe967dc8e513`
- `porta-john-42-explodevid.blend` `db475b921d9e384ddf788e71760c4bd6dbe750e37c5e4fb24c820080fe7abf5e`
- proof `af44a56f918ddc7a1c003fa43c1e888eb657ad4c4c92d60ab4afc42a769f9e16`
- labeled proof `9eaac295b8f5764a7f7a780fd9738b62e5e8b25bc727049a21758d5e0293c11f`
- full clip `6a06e6af3e8a220ffc02034a1aec3bc4e6c899b22ea07b8ed4859649cd85a934`
- labeled full clip `381f809e14cba4f61e09f3fc75e43bf180ef58aa6309edbe5f35721c65c014de`

## Rebuild

```bash
blender -b -P film/blender/build_scene.py -- \
  --source film/source --out film/blender/porta-john-42-explodevid.blend \
  --shot explodevid --aspect 16:9 --res 1280 --samples 56
```

The assembled hold keeps caps at the documented 17 mm proxy and leaves switch pockets empty. Native parts only. Caps stay blank until native legend meshes exist.
