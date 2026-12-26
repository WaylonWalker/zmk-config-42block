# V9a native MX hot-swap negative, original marker only

User explicitly confirmed Ø0.05mm topology-only marker, not physically load-bearing and below common slicer print resolution. Do not enlarge. Original reference STEP not included; native source generates all candidate material without reading any reference. Experimental print-test coupon uses original upright orientation. No physical fit/print or slicer test.

Generate with CadQuery 2.7.0: python direct_test_v9.py 0.05
This produces native cutter and nominal 30×32×16.74mm coupon STEP/raw STL. Raw direct serial CSG with unchanged standard tolerances; no optional face unifier and no mesh repair. Marker .05 only. The topology-only neck does not imply physically connected printed material. User is open to printed multiparts, as intended by original source.

## Native construction
V5 true source .3mm outer peg/center and .5mm innermost slot/retainer circular fillets, .4mm sector-specific center lead-in, .1mm contact pads. V6 restored exact Sketch10 marker and deterministic serial native Boolean. V7 corrected Sketch19/Extrude14 chronology, exposing true inner ellipse after cavity cut. V8/V9 refined native rounded wings and two-piece tapered knee; topological tangent seam rejected, then genuine full-reach overlap through the upper gusset fixed it (V9a). Actual Onshape Chamfer18 native 1.5mm/Chamfer19 1mm sequence unavailable in this kernel; tried actual selected outer edge chain after core, failed or returned invalid result (see failed trial log). Native rounded loft and ruled transition are editable independent approximations, not copied surfaces. No recovered reference geometry in generator.

## Verified results
At same .05mm sampled grid and 100k lower-surface samples per direction:
| Metric | V2 | V6 | V7 | V9a |
|---|---:|---:|---:|---:|
| Lower material discrepancy | 1.060% | .22839% | .18544% | .17115% |
| Whole discrepancy | .125% | .027596% | .023048% | .021567% |
| Lower ref→candidate max | .742mm | .268mm | .255mm | .18242mm |
| Lower candidate→ref max | .788mm | .360mm | .372mm | .18433mm |

Lower missing1.51375mm³, extra .298375mm³. Lower mean .000798/.000936mm, p95 .000546/.000572mm. Both remaining worst surface points in outer rail/web, still approximation; no exact equivalence or certified Hausdorff. Previous V6 analytic cylinder comparison verified 14 native fillet cylinder radii/axes/bounds within 1e-7mm; unchanged source features.

V9a direct native one valid solid coupon 13385.438661626413mm³. Same actual original blank cut one valid solid 13384.199200900022mm³. Independent direct raw STL 38,760 triangles, one positive-volume component, zero boundary/nonmanifold/degenerate/winding defects. Raw exact topology self-audit included. Independent upright geometric support screen remains major primary roof144.55mm² max previous-layer growth4.1mm, upper64.5575mm² max3.1133mm, matching original prior baseline. Actual slicer/bridge performance unknown. Print-test only.

Audit scripts expect private original key-tool-hot-swap.step next to compare_caps.py, not included. They compare, never generate or modify candidate material.

## Named-control source revision (same V9a nominal geometry)
All invented rail/chamfer approximation shape-control ratios, overlap distances and transition heights are now explicit editable Rail dataclass fields, not hardcoded procedural values. Nominal cutter and actual direct coupon reproduce exactly 9998.614783565328 and 13385.438661626413mm³. This package retains the independently verified same nominal STEP/STL. Source generator asserts original user-confirmed marker exactly Ø.05mm.
Independent source parameter exercises in param_named_test.py:
- knee_start_ratio .51→.53: valid one-solid cutter 9998.734020923492mm³ and valid one-solid actual direct coupon 13385.319424237132mm³.
- lower_chamfer 1.5→1.6: valid one-solid cutter 9999.110395128902mm³ and valid one-solid actual direct coupon 13384.943046026048mm³.
No claim those modified variants have passed raw STL or physical fit; they are editability proofs only. Nominal artifacts remain V9a, strict raw reviewer passed.
