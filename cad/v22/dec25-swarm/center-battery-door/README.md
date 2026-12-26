# Native Porta John center battery and common M4 socket-head door

**Partial native center stage, not a production or print-certified center.** All operative geometry is generated from native CadQuery features. Owner's original STEP/STL files are used only in separate reference audits and are excluded.

## Original-geometry benchmark

- Source battery FeatureScript `Pasted text (2)(20261214-153853).txt`: Sketch1 32×50 mm, Extrude1 10 mm; Fillets1/2 R4; Sketch12 35 mm side extension, Extrude11 4 mm, Fillets10–12 R4. Native analytic tangent arcs for the added side pocket and true circular roof fillets. Real 36×54 door outline and rear lobe R6.75 at y32.5, neck length18; Sketch5 offset 2 mm, Sketch6 outward offset .5 mm, Fillet4 R4, true analytic tangent calculations and native solid perimeter. Native 0.2 bottom rim chamfer. Original rear plate insert uses previous exact native revolve. The front latch profile uses original 45° chamfer theoretical corners and native R0.5 rounds, native extrusion and end fillets; remaining side transition/fillet discrepancy is acknowledged. Positioned via original -90° Z rotation, translation (0,25,1).
- Scoped independent valid Boolean comparisons: original main upper chamber 11,716.597 mm³, extended upper 887.395 mm³, lower rim 8,727.234 mm³, original rear insert 718.022 mm³, **zero missing and zero extra in each**. Baseline before latch was 432.429 missing /5.411 extra mm³. Added a native source-derived latch geometry, +415.989 mm³; full revised cutter adaptive volume 27,256.0053448 vs original 27,267.0202373 mm³; **20.036853 missing / 8.973955 extra mm³**, valid Boolean comparison, 29.010808 mm³ unsigned difference (0.1064% of original volume). The remaining lower junctions are not exact; no claim of perfect match or physical retention.
- Genuine dimensional edit: 32→32.2 mm battery width regenerated native outer/extension/rim/latch geometry, one valid solid and +145.344 mm³ change. See `battery-edit-audit.json`.
- Center geometry agent provided original-source-native `case_outer.py` and `seam_native.py`. Center stock source regenerates the full native 23 mm original stock and exact seam cutter, no reference body. This run used the independently generated native intermediate `native-center-stock.step`, included for repeatability. Battery, reset (unblended) and original front insert cut into that actual center. Battery removes 19,898.721 mm³, reset 1,062.215, front insert 730.114; result one valid center BRep, 335,639.585 mm³, valid STEP roundtrip. All three tools pairwise have zero overlap. Six candidate joint keepout envelope tests have zero intersections with these tools (not a completed seam fit test). Updated rear-facing bridge pocket (x±77.6..143.4, y72.1..77) is outside hardware bounds x≈±40; no direct combined solid assembly performed.
- Raw integrated STL **FAILS** topology: 65,347 triangles, one component, 13 exact degenerate pole triangles with corresponding 13 boundary/nonmanifold edges. The earlier latch-free center had five duplicate pole records; ten fresh reimports and raw tessellations retained those five. Native rounded spherical poles are exact features, and no filter, welding, repair or changed-radius hack has been used. Do not print the raw diagnostic STL; use STEP for design review. Further mesher work remains.
- Upright geometric support screen on raw center diagnostic (despite defective mesh, degenerate records at poles are zero-area): 115 layers at 0.2 mm, XY sampling .15 mm; 62 layers with steeper regions, largest two-sided span 37.05 mm (large battery roof/rim level), zero unbounded sampled patches. Same original center reference STL, same sampling/orientation: original rim z1.1001 mm also max37.05mm, steep area379.057 mm² vs new384.007 mm². At z11.1001 battery roof original max32.55 vs new29.7 mm. Full original max53.7 mm/unbounded32.557 mm² is not directly comparable because original contains additional features and mesh defects; do not claim full-center printability improvement. The large local bridge reproduced existing geometry, but actual slicer/material validation remains required. See original-center-support-audit.json. Raw mesh gate remains failed even if original has same bridge.
- Remaining features: small battery side/retainer transitions, reset R6 (previously 12.393 mm³ missing), power switch, controller holder/pocket, full center harness/returns and vents, final seam/cover integration, universal M4 front hardware, actual battery and hardware fit. This does not supersede full previous original reference or establish a complete manufacturing center.

## Separate deliberate M4×8 SHCS door variant

This new hardware variant uses the original **native source outline**, but intentionally changes the screw boss/pocket and positive front latch tab. It does **not** replace original benchmark center in this package. One common provisional fastener: M4×8 socket-head cap screw, head diameter 7 mm ×4 mm height; actual supplier and heatset model still to be selected; nominal insert Ø6.3×4 mm, pilot Ø5.6 ×4.5, Ø8.5 cap-head access, shaft Ø4.5 clearance. No countersunk or button heads.

- Cover native 36×54 plus rear lobe, 2 mm thickness with real 0.4 mm chamfers around top/bottom outer profile. Rear positive boss with internal head pocket, seat and screw shaft pass. Head top recessed 0.45 mm below door bottom face, 4.0 mm nominal thread engagement, screw tip exactly at insert end, 0.5 mm bore margin plus true 45° apex. Local front tab deliberately conservative 22 mm wide with sloped 45° root and distal ramp.
- Actual original-datum local mating-stock coupon and separate screw envelope: valid Boolean **case/door, screw/case and door/screw each 0 mm³ interference** in final assembled position. This is an envelope check, not actual thread/retention certificate.
- Sampled installation path: straight vertical at 10° open is obstructed, as expected for keyed tongue. With door 10° open (pivot local y −27,z1.5), shift 1 mm toward rear, raise from z−4→0 in 1 mm steps (zero overlap each), slide forward 1 mm in .25 mm steps (zero), rotate closed in 2.5° steps (zero). See `door-variant-v2/insertion-samples.json`. Continuous path, elastic tolerance and physical insertion still need test.
- Native door raw STL 3,760 triangles, one exact-coordinate component, zero degenerate/boundary/nonmanifold/winding defects. Geometric support screen at .2 mm layers, .1 mm XY: 27 layers, only one steeper region (annular screw-head roof), bounded 7.8 mm max bridge, zero unbounded pixels. Print flat outside face down, tab and screw boss upward. No slicer or physical support-free print yet.
- Do not assume actual battery dimensions or insertion force. Prototype cover is intentionally separate until universal M4 standard and whole center mating design are approved; use actual selected hardware and fit coupon first.

## Build

CadQuery 2.7.0, NumPy, SciPy, Matplotlib.
```sh
python center_stage.py --native-stock out-latch/native-center-stock.step --out out-latch
# or regenerate outer and seam directly from source (slower)
python center_stage.py --out out-latch
python door_m4.py
python door_path.py
python support_screen.py door-variant-v2/door-PRINT-IF-GATE-PASSES.stl door-variant-v2/door-support.json
python render.py
```

Original STEP files omitted intentionally. Optional `audit_battery.py` needs the owner's authorized reference `battery-tool.step` in private audit path; it is independent of generation. No GitHub changes.
