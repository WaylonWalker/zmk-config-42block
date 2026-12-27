# TickleMyKeys: first physical fit checks

> **Historical engineering test kit (pre-permanent-mark).** The named archives below are legacy calibration references, not current indexed/engraved print releases. Preserve already printed specimens and their measured results. For new production or calibration exports, require an exact assigned part number and revision, native verified embedded mark, and relevant fit evidence. Do not infer a current printable kit from these historical filenames.
These are source-native, small physical test coupons, not a finished keyboard or a promise that the printer will pass. Original owner-proven MX negative and .05 mm marker unchanged.

## 1. First print
- Print **START-HERE-native-fit-plate.stl** (73 × 39 mm) on the A1 in the supplied flat, Z-up orientation. It has five separate shells: MX sample, M4 case pilot, M4 plate, bridge test and its removable support.
- Use your intended case filament, same nozzle and wall settings, and normal layer height (e.g. .4 mm nozzle/.2 mm layer). Set slicer supports **OFF**, don't rotate or auto-arrange the shells, and preview all layers. The Ø.05 topology-only MX marker is not meant to be printed as a load-bearing bridge.
- If you prefer, print individual named STLs one at a time; start MX, then M4, then support coupon. The second front-lap plate can wait. CAD solid material volume first plate ~15.13 cm³; actual print time and material from your slicer.

## 2. MX switch and hotswap socket
Coupon 26 × 34 × 10.1 mm, actual production bottom and key-seat heights, no enlargement.
1. Check the printed holes and retainer for sag, plastic strands or missing small features; compare with original working keyboard.
2. Seat your actual hotswap socket from underneath, then your actual switch from above in the correct terminal orientation. Use normal hand pressure, not force.
3. Verify switch housing/flange sits flush, clips snap in and hold, socket remains seated, switch travels and returns, and pins enter their contacts. Add one short insulated wire to check clearance/access; unplug/avoid powered electronics.
4. With a multimeter, test the two switch contacts: open when released, continuity when pressed. Remove/reinstall switch once without loosening socket.
5. **Pass:** normal insertion/removal, no cracks or bent pins, firm retention, working contact. **Fail:** photograph where it binds and measure actual body/pin/socket dimensions and printed opening; do not enlarge original negative without evidence.

## 3. Common M4 visible plate and registration
Case 18 × 18 × 18 mm; plate 18 × 18 × 2 mm plus original boss. Nominal cylindrical recess Ø7.50, .4 ×45° entry to Ø8.30, flat bearing seat, shaft Ø4.50. Ø10.50 boss in Ø11.00 recess gives .25 mm radial registration clearance. Same M4×8 SHCS nominal Ø7 ×4 head, 3 mm hex. Nominal short insert Ø6.3 ×4, pilot Ø5.6 ×4.5, verify the insert you actually have.
1. Measure your screw and insert. Hand-fit the round plate boss into case before installing the insert; face should seat flat without forcing.
2. Heat-set only if actual insert matches the pilot/stock/material; use normal established technique. Let it cool.
3. Insert the M4×8 by hand to start, use 3 mm hex access. No high torque: it should seat without spinning insert, rocking plate or cracking.
4. Measure cap face recess from outside (target .45 mm nominal), inspect no protrusion, and confirm plate remains flush; nominal engagement 4 mm.
5. **Pass:** proper registration, recessed steel head, intact material and repeated hand assembly. **Fail:** record actual pilot/head/insert dimensions and any binding or stripping. This is not a load-rating test.

## 4. Removable native support gap
Primary coupon tests a 28 mm bridge and .20 mm nominal roof gap above a separate support rail. Start with .20. Let cool, remove the rail through the open underside using fingers/pliers; inspect roof sag and whether material fused to the support.
- **Pass:** support comes out cleanly, roof untorn/unwarped, and no large strand sag.
- If fused or too loose, use optional .15 and .25 co-print gap coupons. Check slicer preview: .20 mm layers may quantize these gaps to the same physical layers. Change test layer height or compare a visibly distinct gap; do not claim a smaller gap without seeing distinct layers.
- Repeat on your exact production filament/profile before printing battery/nRF body. Remove every sacrificial support before inserting electronics/battery.

## 5. Optional second print: front joint registration
Print **SECOND-front-lap-fit-plate.stl** only after initial fit checks or when ready to evaluate PortaJohn seam. Two native halves, 58×20 mm combined. Chosen front direct vertical two-rail stepped lap local candidate: station x−4.6089, side reach9.0, clearance .25 mm, common M4×8 and nominal short insert. Generic local stock; actual relocated complete keyboard joint remains pending. Earlier angled-front/bridge mechanisms not used.
1. Bring halves together by hand without screw. Check both datum seats, top/bottom flushness, side wiggle and even seam; slide apart without trapping.
2. Measure printed clearance, any step, and bridge under the lap. Then fit exact hardware, hand-start and tighten gently. Never use a screw to pull a mis-seated seam together.
3. **Pass:** hand assembly with flat faces/locator, no binding, driver access, firm seated screw. **Fail:** note whether clearance, first-layer elephant foot, warp or hardware causes it; do not force.

Native STEP and pure source code plus actual mesh/geometry audits included. All separate raw source meshes passed exact degenerate/boundary/nonmanifold/winding checks; optional arranged print plates intentionally have 5 and 2 disconnected components respectively, checked accordingly. Geometry-support screens are not actual slicer/physical tests. Report your measurements or photos back and do not print full case until the critical coupons pass.
