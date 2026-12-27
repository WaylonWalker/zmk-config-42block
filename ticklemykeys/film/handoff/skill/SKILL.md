---
name: product-film
description: >
  Produce a geometry-locked tabletop product film from real CAD or source
  stills: research lighting and camera craft, write a reusable scene, render
  a short proof shot first, then a paced cut with storyboard, recipes, and
  QA against the source. Use when the user asks for a product video, product
  film, tabletop cinematography, CAD product render, Blender product
  animation, hero shot, exploded view, or a Tickle My Keys / Porta John film.
---

# Product film

Make a short product film that stays faithful to real source geometry. Read [references/lessons.md](references/lessons.md) before lighting or camera work. Build the Blender scene with [scripts/build_scene.py](scripts/build_scene.py).

## Hard rules

1. Treat the named CAD, mesh, manifest, and gallery stills as the source of truth. Verify hashes when a manifest lists them.
2. Render the product from CAD-derived meshes. Keep the product geometry-locked in Blender.
3. If only a still exists, use a restrained 2D push-in or light sweep. Leave unseen faces unshown.
4. Show only features that exist in the source. Leave out keys, screws, wiring, ports, and internals unless those meshes or photos exist.
5. If the source is an engineering preview, say so on the end card. State development status as given.
6. Image or video generators may make non-product background experiments only.
7. Use licensed or original assets. Keep the cut silent unless the brief supplies licensed sound.
8. Render a three-second proof shot and inspect it before a full film.
9. Save work for handoff. Keep the package local.

## Workflow

1. **Collect source.** Download meshes, stills, and the manifest. Record SHA-256, units, bounding boxes, triangle counts, and stated limitations.
2. **Study the stills.** Count parts, pockets, seams, and visible hardware. Note gallery false-color if present. The film palette may follow the brief; the silhouette must follow the mesh.
3. **Research craft.** Use the official Blender and ARRI pages in the lessons file. Capture lighting, lens, motion, and color-management choices with URLs.
4. **Write the brief into shots.** Typical 15s industrial cut: material close-up, slow hero arc, native exploded or underside only if source geometry exists, locked hero with exact titles.
5. **Build the scene.** Import CAD at real scale. Keep source parts as separate objects. Shade with Principled BSDF. Light with large area sources, bounce, and negative fill. Use a long lens for hero frames.
6. **Proof.** Render lookdev stills, then 3 seconds of the opening shot. Check silhouette, pocket count, seams, exposure, and material against the source stills. Fix before continuing.
7. **Full film.** Render 16:9. Render 9:16 with a reframed camera so the product stays in frame. Put titles in a 2D overlay so the type stays exact.
8. **QA.** Build a contact sheet of film frames beside the source stills. List anything unverified: print color, physical fit, missing hardware, mesh reduction, render limits.
9. **Handoff.** Save blend/script, meshes, stills, recipes, storyboard, cuts, contact sheet, and a short unverified list.

## Shot defaults

| Beat | Camera | Motion | Light |
|---|---|---|---|
| Material / edge | 85–100 mm, close, low | Slow push or lateral slide | Grazing key, low fill |
| Hero arc | 70–85 mm, three-quarter | About 30° orbit, ease in/out | Soft key, bounce fill, rim |
| Exploded / underside | 50–70 mm | Slow separate or underside drift | Keep cavities readable |
| End hero | 85–100 mm, locked | Hold | Same studio, titles in safe area |

Use Cycles, real-world scale, Khronos PBR Neutral or AgX, and modest motion blur. Prefer keyed cameras with ease-in/out over handheld noise.

## Output package

- `SKILL.md` and lessons with source links
- Storyboard, camera/lens recipes, lighting recipes, shot prompts
- Reusable Blender script and `.blend`
- Proof clip, then 16:9 and 9:16 cuts when rendered
- QA contact sheet and unverified report
