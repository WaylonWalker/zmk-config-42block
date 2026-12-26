# December 25 native same-material topology remedies
These two source milestones preserve previously approved native geometry
while correcting raw STL parameter-pole export defects. No meshes, binaries,
original files, images or private paths included. Extends dec25-swarm without
overwriting any prior checkpoint.

- standard-cap-transverse: original accepted standard v22 cap with only
  geometrically equivalent full sphere transverse parameter axis, direct
  untouched STL export. Independent raw 81,210 triangles, zero topology
  defects, one connected mesh. No feature dimensions changed. Nominal
  accepted vs transverse adaptive BRep delta below .0002mm³; original
  sampled max .0559mm, p95 .0353mm. Physical stem fit remains unverified.
- center-transverse: native R4 battery roof and R.5 latch true analytic
  spheres/cylinders with equivalent transverse angular patches. Prior native
  battery valid Boolean old/new missing and extra both zero; full center
  adaptive delta +.000182mm³. 77,332 actual raw triangles, independently zero
  topology defects, one connected mesh. This supersedes older center
  diagnostic raw export failure (13 poles), not remaining design gaps.
  Original-like 37.05mm bounded bridge roof still needs real slicer/print.
  Reset R6, battery residual, final direct M4, cover/return/wiring unresolved.

## Source-only reconstruction
Rebuild input native-center-stock.step, prior-native-center.step and
power-tool-positioned.step from the earlier dec25-swarm center-battery-door
and center-power source generators. The names are native-generated own
intermediates, not original CAD. Supply them locally to center-transverse
scripts using the documented inputs. Do not use original reference STEP.
Run component README commands with CadQuery 2.7.0 / NumPy / VTK / SciPy. No
whole keyboard manufacturing certification or real hardware test implied.
