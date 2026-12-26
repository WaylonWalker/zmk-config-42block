# Native Porta John center power pocket – v2

Source-native engineering checkpoint. Actual center geometry now contains battery/retention, reset and original front insert benchmark, plus native front power pocket. **Do not print the complete center** yet. Raw mesh still has the previous battery spherical-pole export defect. Includes a raw-clean local front power coupon.

## Original power cutter recovery

Original FeatureScript Pasted text (5).txt: Sketch1 12.5×6.5 chamber, Fillet3 R1, Sketch5 16.2×10.2 mouth, Fillet4 R3.1, Sketch13 15.2×9.2 shoulder, Fillet6 R2.5, Sketch7 12×6 extended tip with R2 corners and 18 mm total depth. Source chamfers and R.2 rounds. Profile symmetric in X/Z. Native rounded section extrusions, true ruled shoulders, and edge fillets. Feature locations inferred from exact analytic tangent endpoints; no original STEP or meshes used in build.

v1 incorrectly interpolated unlike corner radii at rear shoulder. v2 uses actual native 45° offset-conical shoulder intersected with straight chamber, allowing wider R2 tip corner to start clipping smaller chamber corner before flat sides. All eight R.2 transition-round groups now succeed. No mesh-copy, arbitrary vertex fitting, or relaxed gates.

- Whole coincident Boolean of v1 resulted invalid/exception; not used to claim exactness. Valid scoped Boolean checks of straight mouth, shoulder, chamber, tip and rear chamfer established original geometry (1,269.86 mm³ audited; local tip after rounds tiny +0.000437 discrepancy in v1). v2 improves rear transition directly.
- Independent v2 full 100,000 surface samples each direction: worst sampled 0.040956 / 0.040549 mm (v1 0.294843 / 0.365237), p95 0.001158 / 0.001171 mm. Common-grid 0.05 mm occupancy: original 1634.621 mm³, native 1634.266875 mm³, missing 0.422750 mm³, extra 0.068625 mm³, **0.03006% unsigned sampled discrepancy**. BRep original adaptive volume near 1633.727 mm³, native near 1633.325 mm³. High-fidelity native approximation, not exact certification.
- Real edit chamber width 12.5→12.7 mm, valid one solid regenerated, +14.513722 mm³; all eight radius features again succeeded.
- Positioned original front datum x0,y−48,z6 (original audit envelope x±8.1,y−48..−30,z0.9..11.1).

## Actual native center integration

Input native-center-before-power.step is prior generated source-native center from battery checkpoint, not reference. Included as build intermediate; corresponding full source in prior center battery M4 package. Subtract native power tool: valid one solid, 1633.326 mm³ removed, final center 334006.259 mm³. Whole center still lacks final reset R6 junction, remaining battery side details, full wire routing and universal hardware assembly. Retains original front/rear insert benchmark, not separate M4×8 door as final integrated hardware. Do not print whole center.

Actual local native front section cropped x±18,y−48..−28,z0..23, 36×20×23 mm fit coupon with power cavity open at front. STL raw **38,776 triangles, one exact-coordinate component, zero degenerate/boundary/nonmanifold/winding faults**. No mesh repairs, no full triangle-intersection or physical fit test.

- Upright z0 on build plate, same as original, front horizontal power opening facing side. Actual local 115-layer screen at .2 mm layers, .1 mm XY: 9 steeper layers, max two-sided bridge **14.2 mm**, zero unbounded sampled patches. Original reference front region same sampling: max 24.6 mm, unbounded max3.35 mm², includes other cuts/mesh differences so not directly equivalent. New local geometry has no larger measured span. Actual slicer/material/support-free print not verified.
- Current center raw topology still 13 degenerates at exact battery roof/latch poles, 13 associated boundary/nonmanifold edges, one mesh component. Six additional direct native Watson/Delabella triangulator settings on unchanged prior native BRep retained 13 degenerates. Exact native NURBS representation experiment returned invalid BRep, rejected. Earlier fresh tolerance changes also failed. No mesh filtering or repair. Use review STEP, not raw diagnostic STL. Mesher blocker, not permission to change source feature dimensions.
- Power pocket x±8.1,y−48..−30 far from M4 front ±56.9 or rear stations in x±77.6..143.4, y72.1..77; no interference with agreed keepout envelope bounds. User preference for direct through-part M4 socket-head hardware remains separate joint design.

## Controller location

Authored named microcontroller datum x180,y−63 on Top plane. Old v19 proof translation [180,−60,0], right envelope x110..180/y−82..−39; archive actual current/models/right-controller.step. 3 mm discrepancy between authored point and provisional old translation still needs exact transform audit. Controller is in the right palm, not center; no invented central MCU pocket included. See controller-location-evidence.json. Native MCU holder replacement is separate right palm task.

## Rebuild

Python / CadQuery 2.7.0; NumPy, VTK, SciPy, Matplotlib for audits.

    python power.py
    python power_integrate.py --center-native native-center-before-power.step --power-native power-v2-True.step
    python support_screen.py out/front-power-coupon-PRINT.stl out/front-power-support.json
    python render.py

Original references deliberately excluded; optional comparison scripts require owner's authorized reference separately. Native mesher diagnostics are source generated and never pass filtered mesh as strict. No GitHub changes.
