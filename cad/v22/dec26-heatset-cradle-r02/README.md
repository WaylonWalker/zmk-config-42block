# TMK-J01 R02 — partial anti-error insert cradle (provisional)
Keep the already printed, correctly seated R01 for today's cold test. R02 is an unprinted future usability candidate, not a replacement for tested tooling or an instruction to heat-set.

Actual owner initially rotated R04 incorrectly, then correctly seated it and showed a nearly vertical screw in front/side views. The angled exterior ramp is deliberate. A square insert axis is vertical in the fixture's intended pose; the source ramp has 14.106° residual tilt.

R02 retains exact R04 STEP input SHA256 bf7cb5e78a4b3e0651637eb17dda361a1eae8f7e909062008f9d0cba06a42b08 and exact R01 three seating planes. Adds two upright support-free external fence prisms outside the true intended R04 projected envelope: side fence clearance0.32269mm and front fence0.36286mm. Preserves all three nominal contact areas exactly, no correct stock overlap, no illustrative Ø14mm approach overlap, all sampled upward lift draws clear. No changed coupon or bore. Separate fixed-height cold CAD test rejects eight lateral 0.10mm translations (min3.8647mm³ interference) and ±0.5°/±1° fixed-corner yaw (min3.7157mm³); nominal geometry only. Actual 24 proper discrete orientation tests from nominal extreme corner: R01 allowed all 23 wrong geometric registrations; R02 blocks 22 of 23 with >3.8986mm³ overlap. The remaining X+Y-Z- pose is not mechanically keyed. Bore points 96.7° from up (slightly down), so it cannot meet the **HOLE UP** visible requirement. Do not claim all possible positions/tilts rejected. Actual part can rest incorrectly on top; verify it is seated, not rocking. Native front label and tall left straight fence provide visual cold alignment witness; not a hot-tool guide or depth stop.

Raw actual R02 STL: 16,240 triangles, one component, zero duplicate/degenerate/boundary/nonmanifold/winding per independent repository exact-coordinate raw topology gate. Zero downward non-bed faces over45°, zero near-horizontal roofs. Native geometry valid one solid. Print support-free intent: fences vertical, top-open label, no new horizontal roof. Actual tooling/temperature, filament, tip, print/slicer and physical fit remain unverified. Do not heat or force if uncertain. Keep source and old printed R01 separate.

Run from this directory with CadQuery 2.7 and existing source:
```sh
python screen_orientations.py /path/to/compact-label-r04/bundle out
python screen_targeted.py /path/to/compact-label-r04/bundle out
python build_r02.py /path/to/compact-label-r04/bundle out
python audit_r02_pose.py /path/to/compact-label-r04/bundle out
python render_r02.py /path/to/repo/cad/v22 out
python /path/to/repo/cad/v22/native-proof-ci/raw_audit.py out/TMK-J01-R02-partial-keyed-cradle.stl
```
The source input is exact owner-authorized R04 package from the original R01 proof. Source-only ZIP excludes original data and generated geometry. Render derives from actual native shapes only. Part-number/revision is provisional. No private owner photographs included.
