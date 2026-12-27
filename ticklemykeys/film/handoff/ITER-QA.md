# Iteration QA notes

Checked 2026-12-26 against the gallery stills, native layout, and the iterated stills and proof.

This package is an engineering preview. It is not a manufactured or physically validated assembly.

## Review files

| File | Size | Frames | Duration | Audio |
|---|---|---|---|---|
| `film/renders/iter/stills/assembled-16x9.png` | 1920×1080 | still | — | — |
| `film/renders/iter/stills/closeup-16x9.png` | 1920×1080 | still | — | — |
| `film/renders/iter/stills/exploded-16x9.png` | 1920×1080 | still | — | — |
| `film/renders/iter/stills/assembled-9x16.png` | 1080×1920 | still | — | — |
| `film/renders/iter/stills/closeup-9x16.png` | 1080×1920 | still | — | — |
| `film/renders/iter/proof/porta-john-42-iter-proof-16x9.mp4` | 1280×720 | 72 | 3.000 s | none |

The proof is H.264, 24 fps, video only. The 15 s cuts were not rendered.

## Geometry against source

- Left, right, and center STL hashes match the gallery lowers: `b0782180…`, `09082114…`, `e3c888a8…`.
- Assembled silhouette, palm-rest outline, three-part seams, and 42 switch pockets match the gallery iso.
- Beauty frame shows 36 standard caps and 6 saddle caps from native meshes at layout XY and yaw. Cap Z = 17 mm is the prior proxy and is unverified.
- Switch pockets stay empty in the beauty frame. Catalog notes say the assumed switch install pose conflicts, so seated switches are not shown as fit.
- Exploded frame separates the three lowers, lifts the 42 caps, and shows 42 Akko V3 switch assemblies plus available native hardware.
- One native M4 is shown as separated hardware. Station placement is unverified.
- Power holder, power grip, and reset holder are native meshes. Purchased power and reset positives are omitted.
- Controller and battery meshes are display tessellations of native STEP. Catalog STL / world STEP hashes are absent. Fit is unverified.
- Bottom cover, battery door, plate M4 stations, and sockets are omitted. Those native binaries are missing and were requested from Dot.
- No placeholder models were added for missing parts.
- Catalog `joined-original42` lowers were not substituted for the gallery lowers.

## Look

- Planar faces stay crisp. Smooth shading is limited to angles at or below 28°.
- Print texture is part-local Object-Z FDM bands at 0.2 mm pitch, plus fine matte roughness. It is a shader aid, not a measured print scan.
- Palette is neutral graphite and cream. Cream is darker than the first film and still lighter than the graphite sides.
- Lighting is a large softbox, weaker fill, and a narrow rim. Shadows are soft with a visible contact.
- Floor is a seamless cyc. The first-film yellow floating accent is gone.
- Portrait stills use a dedicated diagonal overhead and a dedicated close-up.

## Proof

Frames 1, 18, 36, 54, and 72 keep the assembled board, installed caps, empty pockets, and seamless floor. The camera eases in. No title card is on the proof.

## Hashes

`film/source/HASHES.json` records source files, iterated stills, all 72 proof frames, the proof clip, the iterated scene script, and the iterated `.blend` files.

No film git repo or branch exists. Workspace `/home/waylon/ticklemykeys` is not a git repo. `cad-reference` is CAD source on `feat/portajohn-v22-native`. Hashes stay in this local film package.
