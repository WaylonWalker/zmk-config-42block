# Porta John solid-stock 1 × 3 macropad test

**Native, one-piece construction. Experimental physical fit.** The earlier box-style macropad is superseded for this workflow.

This is a small keyboard cut directly from a solid 23 mm thick body, just as the full Porta John starts with a 23 mm stock body. We generate a rounded stock outline, extrude it, add a native 3 mm top perimeter chamfer, then place and subtract the full native v22 **v2** key-tool three times. Each full key tool combines the upper MX seat/clip/housing/cap clearance, native locating peg and pin cutters, socket profile/retainer core, curved wire exit, rail and provisional web. No imported original STEP, no mesh Booleans, no hollow enclosure or separate lid.

- Nominal pitch 19.05 mm; three centers x=-19.05,0,+19.05, y=0. Top cap clearance is 20 mm wide, so those recesses intentionally merge. Outer envelope 70.1 × 40 × 23 mm.
- The original blank's z=0..23 range is retained, unlike the standalone full-cutter fit coupon which extends below z=0 to show the entire cutter. Key features above and below the switch latch remain part of the same solid.
- Stock body 63,244.38 mm³; final 42,556.00 mm³ (67.29% retained). Individual key cuts remove 7002.63, 6757.53 and 6757.53 mm³ (cap clearance overlap accounted for). A separate 45° peaked open underside raceway joins the three curved wire exits and opens to one side.
- The 3.2 mm wide × 1.9 mm tall open-bottom wiring groove has 45° roof slopes and is a **new experimental local raceway, not a verified original routing pattern or complete keyboard matrix**. No controller pocket/retention, strain relief, M4 case joint, or channel cover is included in this small cut-tool proof. For actual wiring use insulated wire compatible with the selected socket, route with access from the underside, avoid pushing against untested socket retainers, and confirm cable routing and strain relief before use. Wire capacity and terminal mapping need a physical check.
- This uses the stable v2 native key tool, not the in-progress newer rail/web v5 refinement. The lower socket/rail shape is experimental; physical tolerances have not been accepted. Source is self-contained, with dimensional names from original FeatureScript recovery; no original solids are used in build.

## Print direction and support-free intent

Use `out-peaked/case-PRINT.stl` exactly as oriented: **flat underside down; recessed cap channel up**. Upright z=0 is the original stock bottom. Start with 0.2 mm layers and the support setting off, after inspecting the slicer layer preview and verifying bridge capability of your printer/material. Do not flip the model or fill the switch/retainer cavities with slicer supports. Try the switch coupons first rather than force a socket into an untested profile.

We ran an actual STL cross-sectional geometric support screen, not merely a visual guess:

- 115 layers at 0.2 mm; XY raster pixels 0.1 mm. Using a 45° overhang screen with half-pixel tolerance, nine layers have steeper downward regions (socket roofs, curved wire exits, rail transitions).
- Every sampled steeper region had **two-sided straight X or Y bridge anchors**, maximum bounded span 8.6 mm near z=2.7 mm. Largest unbounded sampled patch = 0 mm².
- The extra open wiring groove itself has a true 45° peak, no flat roof. Native curved/planar socket roofs still require bridging, and the exact achievable span depends on slicer flow, speed, cooling and filament. This is favorable geometry evidence for support-free printing, **not a slicer result, a comprehensive printability test, or a physical support-free certificate**; there was no slicer executable available here.
- View `print-direction.png`: actual STL section at x=+4.2 mm through center key showing material, roof, wiring groove, and print direction.

## Validation and regeneration

One valid B-rep, one solid, STEP roundtrip valid; actual exported binary STL contains 101,768 triangles, one exact-coordinate connected component, zero degenerate triangles, boundary/nonmanifold edges or inconsistent edge winding. Mesh volume 42,558.32 mm³, consistent with B-rep. No exhaustive geometric triangle-crossing or physical strength test. See `out-peaked/validation.json` and `out-peaked/support-screen.json`.

Python with CadQuery 2.7.0 and NumPy, plus SciPy/Pillow/Matplotlib for diagnostic images:
```sh
pip install cadquery==2.7.0 numpy scipy matplotlib Pillow
python solid_macropad.py --out out-peaked --columns 3 --rows 1 --allowance 0
python support_screen.py out-peaked/case-PRINT.stl out-peaked/support-screen.json
python render.py
python print_direction.py
```
The allowance is the total width enlargement, not per-side; corner radii increase by half to preserve tangent centers. Change columns/rows, pitch, dimensions or groove parameters in `Design`; default row groove is supported only for a regular unrotated grid. For custom explicit keys (JSON array of x,y,z,rotation,mirror_x), use `--layout file.json --no-route` and choose suitable stock size. Each model must regenerate valid geometry and pass mesh checks. A separate real edit test (2 keys, +0.15 mm allowance) regenerated 51.05 × 40 × 23 mm solid geometry, 68,104 STL triangles and one exact-coordinate component with all topology checks passing (see edit-variant-2-key-plus015.json). Other layouts have not yet been support-screened.

Preview is rendered from actual generated STEP (top, underside, temporary cutaway), not a render-only approximation. No source uploaded to GitHub.
