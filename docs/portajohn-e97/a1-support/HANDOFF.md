# A1 support warning investigation

Baseline: `coord/portajohn-e97` at `4821dda096f33234358239411772a2977247a411`; evidence replay is `4adf4c307efb7247478597a64a60f88f209fa944`. Exact input meshes, resolved profile snapshots and 3MFs are the existing local replay at `/tmp/portajohn-e97-replay-final` and verified source archive at `/tmp/portajohn-e97-ci.lYEVf4bc`.

## Current evidence

The unchanged A1 profile has `enable_support=0`. Slicer toolpaths in the saved 3MFs contain `Floating vertical shell` feature sections on the center part, and Bridge/Overhang wall sections on the listed cases. The 3MF plate metadata records `support_used=false`. These feature tags and their per-layer XY envelopes are recorded in `cad/v22/coord-e97-a1-support/evidence/per-layer-toolpaths.json`. Bambu's UI warning phrases (“floating regions” / “floating cantilever”) are not stored as localized geometry warnings in the 3MF archive; this report does not equate a feature tag with a warning location or infer physical print failure from it.

No geometry change or print-release recommendation is made in this initial checkpoint. Native warning-to-source correspondence, protected interface measurements, bounded orientation/geometry experiments and same-profile re-slices remain pending. Existing STEP/STL inputs and the original 3MF/profile evidence remain untouched.

## Reproduction

```sh
python cad/v22/coord-e97-a1-support/extract_toolpaths.py
```
