# TMK-J01 R01 — insert-setting cradle (provisional calibration tool)
Print the cradle as exported, flat base down. Use the unchanged TMK-9005 R02/N25 and TMK-9006 R04 baseline coupon (the original proof bundle contains its combined print plate). No changes to insert pilot, locators, clearance, or coupon geometry.

1. Cold-fit R04: the exterior X/Y/Z corner drops into the cradle's three open seating planes. Verify no rocking, no debris, and free lift-out. Never force a distorted part.
2. Place on heat-resistant stable bench, ideally clamp the **base extension** (not heated coupon). Keep hands away from hot tool.
3. Match the actual heat-set tip to measured M4 × 6mm insert. Use a vertical guided heat-set tool if available; hand alignment requires a square reference. The jig indexes the **part**, not the tip. Bore axis is vertical, but its visible 45° ramp has 14.1° residual tilt because the bore has 20° yaw. Do not follow the ramp visually.
4. Heat-set according to actual insert/filament supplier guidance; do not bottom or force. Compare intended seat depth along the bore axis; not against sloped face edges. The nominal top plane is at the Ø6.5 entrance relief to Ø5.6 pilot transition (t=4 mm in the source axis coordinate), approximately 1.27 mm below the ramp at bore center; this cradle does not control insertion depth. Do not use fixture as a hot-tool depth stop. Keep the iron/tip/barrel clear of plastic. Check actual tip/body diameter cold; illustrative 14mm diameter envelope has clear access but isn't a measured tool.
5. Hold the part still until insert cools. Withdraw the tool vertically. Remove coupon; thread known M4×8 by hand and compare unaided hand-squeeze/seat to original; record seam all sides, length, height, and free screw engagement. Stop at bind, whitening, melted distortion, or raised insert.
6. Reuse baseline geometry until print/insert/fit causes are isolated. Do not use wrong screws or excess torque.

Actual source: pinned native compact-label R02/R04 proof input bundle (not in this source-only checkpoint), exact R04 STEP SHA256 bf7cb5e78a4b3e0651637eb17dda361a1eae8f7e909062008f9d0cba06a42b08. Replay with CadQuery 2.7.0: unpack original archive then run `python build_cradle.py <original compact-label-r04/bundle> out`. The PNG is rendered from native tessellation (not AI image). Raw export audit and native contact area checks pass. Native seating area 113.57/48.62/82.24 mm², zero overlap, lift clear; screw bore vertical, no hot tip fixture contact in modeled envelope. Fixture is 36×39×10mm. Pocket expands upward; no enclosed roof; actual slicer and print not yet checked. Labels engraved on upward flat extension. Use normal profile, 0.2mm layers, 3+ walls (not one-wall draft), actual slicer preview, no support expected.

Engineering caveat: a supplementary frictionless static equilibrium check of the contact face vertices with an applied unit vertical force at nominal bore seat found feasible nonnegative reaction forces, residual 8.3e-16. This is only ideal geometry, not measured stress, creep, handling safety, torque or heat resistance. Exact ramp surface is not perpendicular to hole; a fixture cannot fix previous deformation. This is a diagnostic aid, not a production tool.

The baseline combined STL in the separate engineering proof bundle is the unchanged byte-for-byte original print plate; print separately from the cradle or arrange it on same slicer bed without changing orientation. No actual printing or physical testing of this fixture has occurred.

## Source provenance and replay

Historical baseline repository WaylonWalker/zmk-config-42block commit 292068269377e65fe2867020d0273df28f8c79d2 supplied native V3 determinate source. The subsequent direct compact-label R02/R04 proof is a distinct generated input, not claimed to be the commit tree. Rebuild requires that independently verified native proof bundle (source-repo/cad/v22/dec26-determinate-alignment-coupon/determinate.py, source-repo/cad/v22/dec26-common-m4-station-dfm/raw_audit.py and proof/TMK-9006-R04-compact.step; diagram also needs proof/TMK-9005-R02-compact.step). Scripts receive a portable bundle root, and use exact pinned R04 STEP hash; combined plate verifies the original two-part STL hash. Source-only checkpoint intentionally does not include generated BRep/mesh/renders or photos. This does not change or qualify historical source.

From repository root with CadQuery 2.7.0, NumPy, Matplotlib, DejaVu Sans Mono: 

```sh
python cad/v22/dec26-heatset-installation-cradle/build_cradle.py <bundle-root> <output>
python cad/v22/dec26-heatset-installation-cradle/diagram_steps.py <bundle-root> <output>
# Copy exact original two-part STL to output before combining:
cp <bundle-root>/proof/TMK-9005-R02-and-9006-R04-print-plate.stl <output>/
python cad/v22/dec26-heatset-installation-cradle/combine_plate.py <bundle-root> <output>
```

Provisional TMK-J01 R01, not a released/catalog-numbered part. Native proof: one valid solid, exact zero coupon overlap, contact X/Y/Z 113.57/48.62/82.24 mm²; straight lift 0.25–40 mm clear, raw STL 9312 triangles with zero degeneracies, boundaries, nonmanifold, winding defects. Separate 3-shell plate bounds 50.5×74 mm, 17 mm min separation in Y; original two-part triangle records byte-for-byte unchanged. No physical fixture qualification.
