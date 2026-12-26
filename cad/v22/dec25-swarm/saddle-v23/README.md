# Native saddle cap (source R6 + R1), experimental print test

This is the native saddle/thumb cap only (six total in original Porta John). Accepted standard cap is unchanged. No original cap STEP or mesh is used in generation; the independent audits alone import private original non-print STEP (excluded). No mesh repair or copied surface. Physical fit/print untested.

## Build
Python/CadQuery 2.7.0 plus NumPy, VTK, SciPy and Matplotlib for audits. All substantive feature dimensions editable in Saddle dataclass; build:
    python saddle_r6_v23.py native-saddle-transverse.step 1
cap(Saddle(...)) returns direct native CAD. Build creates strict raw canonical STL. Keep assembly orientation: z=-2..5.621; asymmetric toroidal dish is positive Y, matching original non-print audit. Use canonical STEP/STL for assembly layout, not print-rotated mesh.

Original source dimensions from Pasted text (4)(1).txt: bottom18mm rounded-square R4, tip14.5 R6 at z5.65, source normal-to-profile loft start, full R30 sphere bottom z4.8, true 2mm shell, positive-Y sweep of R30 circle along R100 arc (native torus major130/minor30), source R6 dish-rim and R1 outer overflow blends, Ø5.4 stem boss, 1.17×4.1 MX cross, R.3 vertical fillets, .2 entry and R1 boss-root. Loft uses explicit cubic Hermite endpoint interpolation with zero start derivative and estimated 1.5× secant end derivative. Not exact proprietary Onshape interpolation. Geometry from direct native sketches, loft, shell, revolved toroidal sweep, cuts and fillets. Original R6 failed native rolling-ball operation on narrow shell; solved by generating exact R6 on wider native sacrificial stock, restricting native cap to that lip, then applying source R1 outer blend. Sphere parameterization uses transverse axis with same physical sphere, moving tessellation poles outside cap; not mesh repair.

## Nominal digital verification
Common 100k surface samples each direction:
- old v17 p95 .2851/.2006mm; max .7061/.7039mm
- new p95 .02478/.02465mm; max .06638/.06542mm (remaining localized inner shell side, not stem/dish)
- .05mm cell-center material mismatch 58.50→8.59mm³, new triangle signed volume +.0765%; bbox max difference .00014mm.
- normal angular comparison away from sharp edges (>20° feature, .05mm exclusion): p95 4.355°/4.317°, max11.47°/12.59°; old p95 33.43°/29.89°. All-surface max at sharp edges not certified.
- one valid BRep and untouched canonical STL 55,172 triangles, zero boundary/nonmanifold/degenerate/winding issues, one connected positive-volume component.
- real edit proofs: source stem width1.17→1.27 and sweep radius100→105 independently regenerated valid one solids with changed volume; modified variants not print-certified.
Original STEP's default/adaptive integrated volumes conflict with triangulated volume; do not claim volume match from inaccurate default integration. Compare signed mesh and common sampled material separately.

## Source print orientation vs alternate
Original FS Transform4 rotation about stem axis, then Transform1 102° about horizontal Frontplane sketch line and Z offsets 8.55+.4mm. Canonical reference dish handedness is aligned with source; apply +102° X tilt based on its line direction. SADDLE-source-102-print-orientation.stl uses this tilt, then drops actual BRep z-min to bed (not original translation leaving ~.28mm gap). Raw strict geometry passes 51,172 triangles, one component, no topology defects. Both sign interpretations evaluated; script exposes them if original local axis convention differs.

Layer geometry screen .1mm XY/.2mm layers, 45° growth with half-pixel discretization guard; compares previous layer straight X/Y bracketing. Source +102° tilted candidate 37 risky layers, max bounded bridge14mm, max unbracketed patch28.03mm² at z.3001; original same tilt35 layers, max bridge14mm and max unbracketed patch28.15mm². Minus102 candidate35 risk layers,24.71mm² unbracketed vs original36 layers,24.32mm². Thus source tilt does NOT geometrically prove support-free printing. Original source orientation preserved as option; check slicer/support/adhesion before printing.

SADDLE-upright-bridge-test.stl alternate bed-grounded upright test: 5 risky layers, max bounded bridge14mm, zero unbracketed XY patch. Original upright same 5 layers,14mm bridge, zero unbracketed. Raw strict 51,096 triangles, one component, zero topology defects. Better for geometry-only unsupported islands but 14mm bridge span still needs slicer/physical validation; no actual print result. Neither print orientation is canonical assembly geometry.

No original geometry or binary reference included. Read-only audit scripts expect private mx-cap-saddle-non-print.step and old saddle STEP in working dir; comparison reference not used by generator.
