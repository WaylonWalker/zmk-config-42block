# Porta John native right-palm nRF controller access – v3

Source-native reconstruction of the **negative pocket cutter**, not a fabricated PCB/holder assembly. Actual native right palm case pocket is cut from source-generated stock and integrated into source-native 21-key right case. No original STEP or mesh is used as an operative geometry. Original private reference is used in independent read-only placement and fidelity audits only; original geometry files excluded.

## Actual placement

Original full-board FeatureScript named microcontroller sketch point on Top plane x180,y−63. Prior v19 local proof explicitly placed the holder at x180,y−60,z0, no rotation. To resolve discrepancy, sampled 6,693 internal/side holder reference surface points and compared against owner original right STL, testing y−65..−57 at .5mm intervals and x/z shifts around best. **Actual matching cavity datum x180,y−60,z0**: median .0000015mm, p90 .010946mm, 92.75% within .05mm. Named point −63: median .807877mm, p90 2.984554mm, 30.79% within .05mm. This is robust geometric placement evidence (sampled not exact Boolean). No center pocket was invented.

## Native source

Original nRF pocket source is Pasted text(20261214-030250).txt. Sketch10 34.2mm lower opening width, 48.8mm length (source y−18.3..30.5 after transform), R4; Sketch11 30mm upper width, transformed x−37.1..−.8 with R4; Transform1 dy19.1,dz−8 followed by authored rotations. Native final local bbox x−62.1..0, y±17.1,z−3..14. Real rounded sketch corners; moving 2mm lower front profile, native ruled loft, rear independent 45° chamfer plane, native R.5 rounds, upper stepped body and roof chamfers. Sketch12 USB capsule 5.5mm center distance +3.5mm diameter, .8mm axial protrusion. Sketch13 wire tail capsule10mm centers +5mm diameter; native 45° lower tail offset cone clipped to actual upper chamfer start (v3). Sketch15/16 two original cylindrical/conical retention posts Ø5.75 and Ø4.5, x−42.1/y±11. True features, no copied surfaces. Lower side/front complex corner blends and tail side junctions remain provisional. One lower R.5 feature at z7 fails OCC and remains explicitly unresolved; other listed lower/upper groups pass. No new M4 holder hardware assumed; original retention negative geometry is the benchmark.

## Fidelity and editable controls

- Native v1 sampled material discrepancy 0.1044%, v2 0.05309%, v3 **0.04514%** at .05mm common-grid voxel audit (missing3.075375mm³, extra8.695500mm³). Original adaptive BRep ~26065.906mm³, candidate26070.711mm³. Bidirectional 100k sampled surface p95 .000617/.000696mm, max .366376/.568757mm at small mixed roof/tail junctions; no claim of exact full holder.
- Independent scoped Boolean comparisons on final native v3 found zero missing/extra for straight lower side (8936.424mm³), upper core (2681.006mm³), distal tail (1608.567mm³), post pair (618.191mm³) and USB (22.808mm³). Final v3 scope audit provided. Whole coincident Boolean invalid; use independent sampled material/surface.
- Genuine edit lower chamber width34.2→34.4mm regenerated one valid native solid, +105.856mm³. R.5 z7 feature remains unresolved both variants, not hidden.
- Exact source V9a full key negative and actual 21-key layout: every holder/combined key bbox is disjoint, conservative gap≥15.064mm, max overlap0.

## Integration and printing

Source-generated actual native right case BRep after 21 V9a keycuts receives holder v3 positioned cut. Actual native stock removes 21,305.934890mm³, keycut body removes21,305.956491mm³; difference −.02160mm³ numerical (independent bbox separation also proves no key overlap). Final right one valid BRep, volume271,956.487232mm³. File out-v3/right-controller-integrated.step. This is a review BRep, not final print. No speculative direct M4 joint or new seam hardware included. Existing cover and wire routes not integrated.

Actual native curved palm crop x110..180,y−82..−39,z0..23 is one valid BRep, 47,422.3725mm³. Untreated raw coupon in out-v3/palm-controller-coupon-RAW-CLEAN-REVIEW.stl: 23,926 triangles, one exact-coordinate component, zero degenerate/boundary/nonmanifold/winding faults. At original z-up orientation .2mm layers, .15mm XY, geometric support screen 115 layers with max34.05mm bounded bridge and zero unbounded sampled overhang. Original palm ROI same sampling max35.55mm, zero unbounded; large roof bridge reproduces original support-free intent but requires actual slicer/material test. User can inspect/support-test a local coupon rather than full right body. No physical holder/PCB/USB fit, routing, thread or complete assembled hardware claim. Full raw post-holder mesh gate tracked separately; prior 21-key right raw topology passed before holder, not evidence for new body. No full global crossing certificate.

## Rebuild

Python with CadQuery 2.7.0; NumPy, SciPy, VTK/Matplotlib diagnostics. Source holder.py regenerates v3 True and False variants. right_integrate.py loads source-generated right stock/right V9a keycut intermediate and holder-v3-True.step; these prior native stock/keycut checkpoints are external to package, source-generated by geometry agent, not original solids. Local independent audit scripts require owner original tool/mesh supplied separately in private audit directory. Generated review right BRep and local palm coupon included. No GitHub edits.
