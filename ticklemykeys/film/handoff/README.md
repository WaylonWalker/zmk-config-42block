# Porta John 42 product film — handoff

Local package only. Nothing here was published or posted.

## Watch

- Proof, 3 s, 16:9: `film/renders/proof/porta-john-42-proof-16x9.mp4`
- Cut, 15 s, 16:9: `film/renders/cuts/porta-john-42-16x9.mp4`
- Cut, 15 s, 9:16: `film/renders/cuts/porta-john-42-9x16.mp4`

Both cuts are silent.

## Read

- Storyboard: `STORYBOARD.md`
- Camera, lens, lighting, shot prompts: `RECIPES.md`
- Source hashes and gallery recheck: `SOURCE.md`
- QA notes: `QA.md`
- Unverified list: `UNVERIFIED.md`
- Contact sheet: `contact-sheet.png`
- Skill: `skill/SKILL.md`
- Lessons with Blender and ARRI links: `skill/references/lessons.md`

## Rebuild

Source meshes: `film/source/artifact/`

```bash
blender -b -P film/blender/build_scene.py -- \
  --source film/source/artifact --out film/blender/porta-john-42-proof.blend \
  --shot proof --aspect 16:9 --anim film/renders/proof/frames/proof_
```

Full sequence: `film/blender/render_film.sh`, then `film/blender/assemble_film.sh`.

Jost Regular is under `film/assets/fonts/` with the OFL license.

## Status

Engineering preview. Titles say In development. The film shows the three CAD lowers only.
