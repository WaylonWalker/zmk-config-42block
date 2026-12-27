# A1 support warning investigation

Baseline: `coord/portajohn-e97` at `4821dda096f33234358239411772a2977247a411`; evidence replay is `4adf4c307efb7247478597a64a60f88f209fa944`. Exact input meshes, resolved profile snapshots and 3MFs are the existing local replay at `/tmp/portajohn-e97-replay-final` and verified source archive at `/tmp/portajohn-e97-ci.lYEVf4bc`.

## Current evidence

The unchanged A1 profile has `enable_support=0`. Slicer toolpaths in the saved 3MFs contain `Floating vertical shell` feature sections on the center part, and Bridge/Overhang wall sections on the listed cases. The 3MF plate metadata records `support_used=false`. These feature tags and their per-layer XY envelopes are recorded in `cad/v22/coord-e97-a1-support/evidence/per-layer-toolpaths.json`. Bambu's UI warning phrases (“floating regions” / “floating cantilever”) are not stored as localized geometry warnings in the 3MF archive; this report does not equate a feature tag with a warning location or infer physical print failure from it.

No geometry change or print-release recommendation is made in this initial checkpoint. Native warning-to-source correspondence, protected interface measurements, bounded orientation/geometry experiments and same-profile re-slices remain pending. Existing STEP/STL inputs and the original 3MF/profile evidence remain untouched.

## Reproduction

```sh
python cad/v22/coord-e97-a1-support/extract_toolpaths.py
```

## Bounded orientation experiment

The exact saved `power-holder.3mf` was re-opened by Bambu Studio 02.09.02.65 and sliced with `--rotate-x 90`, keeping the carried effective A1 profile and support disabled. The candidate was written only to `/tmp/portajohn-e97-a1-orientation/power-holder-x90.3mf`. Its plate bbox is 15.0 × 9.0 mm, versus 33.67 × 22.74 mm for the original pose. The sliced G-code reports one `Bridge` feature section versus seven in the original, 0.64 g versus 0.88 g, and `enable_support = 0` in both. The candidate fits in the build plate and the 3MF was emitted successfully. This is a pose candidate, not approval: the localized “floating cantilever” warning is not exposed in saved archive metadata, and no physical print was inspected. No source mesh or mating geometry was changed; only Bambu's placement transform was applied.

No candidate geometry edits have yet cleared native interface preservation checks. The right shell and center remain under investigation; no print release is claimed.

## Independent layer and placement checkpoint

The replay parser now uses Bambu’s `Z_HEIGHT` comments and counts only positive relative-extrusion motion, including values printed as `E.25`. It preserves actual G-code lines, layer Z and native source XY by removing the original 3MF build-item translation. The earlier coordinate envelopes are preserved at `e92b5db749e32d90d7cea940b97e93f637956cd9`.

| Part | First useful tagged extrusions | Original source X/Y envelope in mm |
| --- | --- | --- |
| Right shell | Floating vertical shell starts L5 Z1.00, G-code line 104461. Bridge starts L6 Z1.20, line 129812. | First floating endpoints X63.35–160.88, Y−13.96–56.09. First bridges X63.43–162.34, Y−32.98–17.58. |
| Center | Floating vertical shell starts L5 Z1.00, line 13501. Bridge starts L6 Z1.20, line 15846. | First floating endpoints X−24.53–54.80, Y−47.02–5.72. First bridges X−27.93–54.79, Y−36.93–44.14. |
| Power holder | First overhang L2 Z0.40, line 2152. First bridge L4 Z0.80, line 2463. | First bridge X−5.21–5.04, Y−47.04–−45.76, source Z1.80, near the source front recess. |

Three support-off pose comparisons used the frozen 256 mm A1 profile. The saved triangle indices match for each original and trial. The largest local serialized coordinate delta is 0.0000077 mm on the right shell; center and holder vertices match. The case flips are rejected for this iteration. Right X180 retains the floating-regions warning and increases bridge sections from 303 to 336. Center X180 keeps 32 bridge sections and increases floating-shell sections from 126 to 165. Holder X90 remains the trial candidate, with 7→1 Bridge and 20→1 Overhang wall tags. Saved archive results keep warning text at plate/object scope. Silence in a saved candidate result does not identify the original warning footprint or establish physical printability.

The earliest right-shell regions span the routed key field, and the center footprints reach the power and battery/service regions. A shell cut requires per-contour correspondence to the exact source and a local proof zone clear of V9a, routing, and joint/driver keep-outs. The available warning text and this broad tagged-toolpath evidence cannot authorize an isolated cut. The eligible next design work is a localized support-free ramp or roof only after that clearance is established. Source geometry edits remain held. Neither case flip nor the holder pose is a print release.

The comparison JSON preserves source and trial 3MF hashes, toolpath counts, warning messages and profile checks. Replay each pose in a distinct output directory with the named baseline file and an empty slicer datadir. Use `180` for right and center, or `90` for the holder.

```sh
bambu-studio --datadir settings --rotate-x 180 --arrange 1 --ensure-on-bed \
  --slice 0 --export-3mf trial.3mf /tmp/portajohn-e97-replay-final/right.3mf
unzip -t trial.3mf
python cad/v22/coord-e97-a1-support/extract_toolpaths.py /tmp/portajohn-e97-replay-final
```
