# Porta John M4 draw-in coupon V2 — direct 45° joint

NEW physical prototype, independent of the earlier printed tapered coupon and complete keyboard. This is a genuine editable native CAD model; no original case shape is imported. All four direct STL files pass raw topology checks and have one connected solid each. No mesh repairs.

## Print today
1. Start with 25-center.stl and 25-side.stl (0.25 mm receiving clearance, matching the clearance the earlier printed coupon used successfully). Import as separate objects, auto-arrange and keep their original Z-up orientation; flat bottoms at Z=0. Do not print as an assembled block. The 15 pair is a tighter comparison if .25 feels loose.
2. Use the full case's actual material/nozzle/profile, ideally 0.4mm nozzle, 0.2mm layers, 3 walls rather than one-wall super-draft. Supports disabled initially, inspect the actual toolpaths at the angled head/insert openings. The prior 8.7mm horizontal tongue shelf is removed. Geometry screen is strong, but no physical print yet.
3. With the parts separate, place the nominal Ø6.3 × 4mm M4 heat-set insert into the angled side pilot along its 45° axis. Verify your real insert dimensions and installation; don't force or overheat it.
4. Slide side into center horizontally with screw removed. Start the SAME M4×8 socket-head cap screw from the underside center at 45°; thread gently. Set roughly 0.30mm initial extra seam opening. Tighten gently, observing the screw pulls side LEFT and DOWN into the X stop and lower 45° datum. No high torque or strength rating claimed. Stop if the part jams, distorts, or bridges sag.

## Measure, not guess
- Use the outboard top band with the two engraved witness marks (not the central tapered seam) as the gap/step measurement point. CAD nominal outer seam gap = 0.10mm, top planes coplanar at Z=23mm. Use a feeler gauge or calipers to measure the same gap before and after tightening; use a straightedge or fingernail to check top step across the marks.
- Record measured X gap and Z step, whether the screw draws the seam visibly closed, whether the underside screw head remains recessed, and whether the angled insert sits flush. Actual nominal head low point is 0.497mm above the underside plane.
- Single lower outboard X stop and single small lower-ramp datum avoid reliance on broad horizontal shelves. Optional measured thin shim may be placed only between the lower outboard X stop faces (y −8.7..−7.9, z 2.2..5.2 in the STEP pose); it increases final exterior gap by shim thickness. It is not necessary to print a shim, and it should not be placed in the screw bearing or insert bore.
- If the .25 pair seats tightly and remains aligned, keep that. If printed parts jam, check elephant foot, burrs, insert protrusion and actual geometry before using a tighter coupon.

## Verified CAD/geometry, not a physical guarantee
Exact native insert and bearing positive guards complete, nominal screw/access/driver/heater/mate overlap zero, horizontal unfastened extraction 0–12mm all zero. At open X gap 0.30mm, tested insert-axis positional shifts ±0.35mm in both perpendicular axes simultaneously, screw/driver/part overlap zero, shifted insert envelope retains ≥0.8mm material guard. At gap 0.50mm, ±0.25mm each axis also pass. At full seat, all tested ±0.35mm combinations pass. This is static geometric compatibility, not measured self-seating force, torque, print shrinkage or strength.

Old .25 geometry screen: center maximum horizontal growth 1.254mm, downward horizontal area 24.53mm²; side half-bridge growth 4.355mm, horizontal area 55.43mm². V2: center growth 0.873mm, area 0.290mm²; side growth 0.971mm, area 0.00785mm². The largest remaining new upright layer risk patches are only 0.405mm² around the angled bore; no broad shelf. Screen at 0.2mm layer and 0.05mm XY samples, not a slicer verification. The screw is precisely 45° from the vertical axis, giving equal horizontal/vertical draw force components in the ideal axis direction. Actual friction and load behavior require physical testing.

We have NOT integrated this generic coupon into actual Porta John source; do not use these test objects as full case parts. Earlier printed successful coupon remains unchanged.
