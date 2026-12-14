# Porta John v7 — plate and accessory review

This is an additive review package. Keep your v3–v6 project and its strict-tested native parts; this package does not replace them. Source geometry is the supplied `porta-john-hotswap-with-plate.step`, not the old nine-part assembly. Coordinates are millimetres, Z up in STL/Sculta; exported GLBs are metres, Y up. Prebuilt GLBs are visualization references, not production-print releases.

## Outputs
- `generated/porta-v7-with-caps.glb`: 11 source assembly solids + 42 cap nodes, 36 standard and 6 saddle. Thumb positions are indices 19–21 on each hand. `layout/cap-placements.json` stores all measured XY/rotation values and the provisional cap origin Z=15 mm. No physical switch seating or stroke clearance has been validated.
- `generated/porta-v7-with-plates.glb` and `porta-v7-exploded.glb`: original 11-part STEP assembly with the two new underside plates. The exploded transforms are for visualization only.
- High-resolution renders: `capped-iso.png`, `capped-top.png`, `plates-underside.png` (2048 x 1500).
- Individual accessory GLBs: both cap types, capsander, reset-button-holder, both battery-tool solids, 110-capboard. The two battery STEP roots share the label `Part 1`; solid 1 is the larger tool, solid 2 is the likely door candidate, not yet verified in its installed position. Do not cut the board with the door solid.
- `assets/`: raw STEP-derived tessellations, plus explicitly named `-review` meshes with isolated triangles removed from the caps and larger battery-tool solid. The raw meshes and original STEP files remain available. `generated/inventory.json` gives counts and diagnostics on the files as packaged.

## Native vs reference
This release introduces reference meshes and import scripts, not new fully parametric accessory reconstructions. The source files named `non-print` are kept as non-print references. Do not treat them as validated printing geometry. Strict checks for the new meshes have not been run in Sculta. The three newly extracted body meshes have topology defects and must not replace the previously strict-passing v6 left-body import or center native model. Capboard has 265,612 triangles and is over the 200k import limit of Sculta 0.4.6. No `--no-strict` workaround is used.

Run individual reference imports with native Sculta from the v7 directory:

```bash
./build.sh v7-plate-left
./build.sh v7-plate-right
./build.sh capsander
./build.sh reset-button-holder
./build.sh battery-tool-solid-2-1
SCULTA_RENDER_SIZE=4096 SCULTA_RENDER_VIEW=iso ./build.sh v7-plate-left
```

`exact/porta-v7-with-caps.sculta` provides editable visual placement but currently may fail on body mesh defects. Use the prebuilt GLB for review. The tool scripts under `tools/` are extraction records; they require Python CADQuery/OCP, trimesh, numpy and VTK and the v3 layout; they were written for the original working directory `/mnt/data` and are not standalone installers.

## Next milestones / acceptance criteria

1. Plate and battery interfaces: identify the exact battery-tool/door transform from the original features, subtract only the negative from the native host, validate screw capture, removal, battery clearance and plate fit; recreate both underside plates with native loft/extrude and individual cut features. Validate each against source cross sections and strict Sculta.
2. Caps: reconstruct measured rounded outer profiles, original top dish/saddle surfaces, skirt and cross-stem cavity; use a real MX stem gauge and check travel/adjacent cap and housing clearance. Reuse standard cap profile for 36 positions and saddle for six thumb positions. Rebuild capsander with clearance relative to the actual cap.
3. Capboard: extract one repeat cell from STEP, its ring/post/cross geometry, then pattern the 110 locations on the measured board; preserve base holes and edge geometry. Avoid 110 coplanar joins. Validate actual cap holding fit.
4. Structural bodies: preserve the strict v6 center and left representations, rebuild the right body from exterior loft + MX cutters + hardware cuts rather than importing invalid meshes. Complete center grooves, joints and battery details. Compare local surface deviations and mating features, not volume alone.
5. Trace parity: `layout/source-sweep-inventory.json` indexes the 30 original sweep features. Recover original centerlines and compare to reference channels. `layout/physical-matrix.json` groups the 36 finger keys in physical rows and columns, and records six thumbs; this is NOT a confirmed electrical netlist. Recover diode/terminal assignments and actual switch/socket connection coordinates before routing. Start with a two-key actual MX coupon, then six keys, then all 21 per hand. Add center harness and controller/battery endpoints; preserve intended access openings only.
6. Clearance: 2 mm nominal round channel, 0.4 mm hard minimum material wall, prefer 0.6–0.8 mm where possible; validate continuous swept envelope including miter expansion. Avoid all unintended cavities, screw holes, plates, battery bay, reset/power, other nets and exterior. Verify final exported solids independently, including connectivity, wall thickness, wire threading and support-free printing. The v2 router coupon passed; this release does not certify full keyboard routing or 0.4 mm walls.
7. Release only after strict builds for all 11 assembly parts, native accessory builds, interference/fit and trace checks, and physical test coupons.
