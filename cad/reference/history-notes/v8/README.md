# Porta John v8 — firmware-driven routing milestone

This is an additive patch/review project, not a print release. Preserve v7 and v3–v6. It includes the v6 center script with four additional native Sculta `tube()` cuts based on the four long transverse radius-1 mm cylindrical face axes in the supplied `porta-john-hotswap-with-plate.step`. The actual original grooves open at Z=0, so we retain open-bottom wire retention rather than enclosed tubes. No electrical net assignment is claimed for these four particular grooves. Their side junctions remain unfinished.

## Build

```
./build.sh
./build.sh stages
SCULTA_RENDER_SIZE=4096 SCULTA_RENDER_VIEW=iso ./build.sh
```

Native geometry does not require external imports. The default uses `sculta` on PATH, or the npm/WASM CLI for mesh-free geometry. `SCULTA_BIN` overrides it. Each build is strict; the stage command runs after each of the four new cuts. Outputs go to `out/`. V8 Sculta execution is not yet verified. The baseline v6 script passed on Sculta 0.4.6.

## Electrical geometry

`layout/firmware-geometry.json` contains 16 nets (12 columns, 4 rows), all 42 key positions and 84 analytically matched pin-relief centers with Z intervals. A/B refers to geometric holes, not the electrical polarity or net. Do not route against an unverified pin assignment. Six thumb keys use saddle caps, all other keys standard. The actual firmware is unchanged; the mapping assumes the top-view physical order.

`layout/original-cylinder-evidence.json` is a catalog of 461 radius-1 mm non-vertical STEP cylinder face axes, including partial faces and repeated/overlapping intervals. It is not a path graph. Do not blindly subtract every record or identify each with a distinct electrical net. The map plots a filtered subset for legibility. Curves, junctions, obstacles, MCU pad positions and diode assignment must be resolved before full routing.

## Verification and limitations

The four new 2 mm cuts were independently performed on the v6 center-feature STEP using OpenCascade. Guard radius 1.4 mm, clipped at the underside (an intentional access opening), excludes 2 mm of the original span at each end. On each sequential cut the entire guard volume was contained in host material (zero outside volume to numerical tolerance). Parallel groove centers are separated by 4 mm in Y. The reference mesh is one watertight connected solid. This is a local nominal geometry check, not a full-board wall certificate or a physical print test. The extended tool ends and joins, cover interference, left/right groove connectivity, actual wire diameter and printability remain unverified. The grooves do not yet constitute complete electrical connections. The v6 center itself is approximate.

`generated/porta-v8-hybrid-with-caps.glb` combines the independently generated center with the v7 reference bodies, plates and caps. It is only a review assembly; it retains the unresolved source-body defects and provisional cap heights. It is not a new all-native or print-certified assembly. The five new v7 reference imports (plates, capsander, reset holder, battery door) passed on the user's machine but are not yet native feature models. The right body, native plates/battery and accessory reconstruction remain open.

## Regenerate

Install cadquery, numpy, scipy, trimesh, matplotlib, vtk in a Python environment. The original STEP and baseline v6 `reference-preview/center-features.step` are in the previous packages. Run:

```
python tools/recover-traces.py /path/to/porta-john-hotswap-with-plate.step /path/to/center-features.step
python tools/preview.py /path/to/porta-v7
python tools/test_v8.py
```

`tools/bridge-only.py` reuses existing recovered layout/evidence instead of parsing the full STEP again. `generated/trace-report.json` documents per-run guard, removal volume and validation. `reference-preview/center-traces.step` and STL are OCC-generated; Sculta source is `native/porta-center-traces.sculta`.

## Next acceptance criteria

1. Strict-build v8, inspect exported grooves and compare to reference.
2. Confirm A/B socket polarity and controller pad geometry from physical hardware.
3. Recover bent and vertical groove paths and seam ports, with explicit net assignment from firmware.
4. Build and verify real two-key/row coupon (switch cavities, pin relief and trace clearance), then the full 21-key halves.
5. Rebuild remaining native structural bodies, plate/battery/accessory models, and certify finished geometry at 0.4 mm minimum except intentional ports.
