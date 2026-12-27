# Iteration 2 QA notes

Checked 2026-12-26 against the gallery stills, native layout, measured Z, and the revised stills and proof.

This package is an engineering preview. It is not a manufactured or physically validated assembly.

## Review files

| File | Size | Frames | Duration | Audio |
|---|---|---|---|---|
| `film/renders/iter2/stills/assembled-16x9.png` | 1920×1080 | still | — | — |
| `film/renders/iter2/stills/closeup-16x9.png` | 1920×1080 | still | — | — |
| `film/renders/iter2/stills/exploded-16x9.png` | 1920×1080 | still | — | — |
| `film/renders/iter2/stills/assembled-9x16.png` | 1080×1920 | still | — | — |
| `film/renders/iter2/stills/closeup-9x16.png` | 1080×1920 | still | — | — |
| `film/renders/iter2/proof/porta-john-42-iter2-proof-16x9.mp4` | 1280×720 | 72 | 3.000 s | none |
| `film/renders/iter2/proof/porta-john-42-iter2-proof-16x9-labeled.mp4` | 1280×720 | 72 | 3.000 s | none |

The proofs are H.264, 24 fps, video only. The 15 s cuts were not rendered.

## Geometry against source

- Left, right, and center STL hashes match the gallery lowers: `b0782180…`, `09082114…`, `e3c888a8…`.
- Assembled silhouette, palm-rest outline, three-part seams, and 42 switch pockets match the gallery iso.
- Beauty frame shows 36 standard caps and 6 saddle caps from native meshes at layout XY and yaw. Cap Z = 17 mm is the prior proxy and is unverified. The pose was not moved for the camera.
- Measured case Z is 0–23 mm. Pocket floors are 3.35 mm. Local pocket rims are 5.98–6.00 mm. Outer rim is 23 mm.
- At proxy 17, standard cap tops sit at 22.652 mm, 0.348 mm below the rim. That is a measured relationship, not a sitting datum.
- Switch pockets stay empty in the beauty frame. Catalog notes say the assumed switch install pose conflicts.
- Exploded frame separates the three lowers, lifts the 42 caps, and shows 42 Akko V3 switch assemblies plus available native hardware, with more gap between parts.
- One native M4 is shown as separated hardware. Station placement is unverified.
- Power holder, power grip, and reset holder are native meshes. Purchased power and reset positives are omitted.
- Controller and battery meshes are display tessellations of native STEP. Catalog STL / world STEP hashes are absent. Fit is unverified.
- Bottom cover, battery door, plate M4 stations, and sockets are omitted. Those native binaries are missing and were requested from Dot.
- Caps stay blank. Native Jost Bold inlay STLs, icon legend STLs, Jost Bold TTF, and cap STEP BReps are absent. No projected or fabricated legends were added.
- No placeholder models were added for missing parts.
- Catalog `joined-original42` lowers were not substituted for the gallery lowers.

## Look

- Planar faces stay crisp. Smooth shading is limited to angles at or below 28°. Fillets remain visible.
- Case and caps read as matte printed plastic. Specular highlights are reduced.
- Print texture is part-local Object-Z FDM bands at 0.2 mm pitch after mesh scale is applied to metres. Close-ups show light horizontal layer direction on the case wall and cap sides. It is a shader aid, not a measured print scan.
- Front faces and contact shadows are lighter than the previous iteration.
- Floor is a seamless cyc.
- Portrait stills use a dedicated diagonal overhead and a dedicated close-up, with the product larger in frame and space above for titles.
- Review stills and the labeled proof carry a Jost `Engineering preview` overlay.

## Proof

Frames 1, 18, 36, 54, and 72 keep the assembled board, installed caps, empty pockets, and seamless floor. The camera eases in. The full board stays in frame at the end of the push.

## Hashes

`film/source/HASHES.json` records source files, revised stills, labeled stills, all 72 proof frames, both proof clips, the scene script, and the revised `.blend` files.

No film git repo or branch exists. Workspace `/home/waylon/ticklemykeys` is not a git repo. `cad-reference` is CAD source on `feat/portajohn-v22-native`. Hashes stay in this local film package.
