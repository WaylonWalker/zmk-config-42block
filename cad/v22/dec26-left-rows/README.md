# Dec 26 — all three actual native LEFT regular rows

**Bounded accepted source CAD stage.** Actual source-generated native left case baseline with 21 V9a source switch negatives, source cap well anti-spike/vertical fillets/1mm rim, plus 3 source regular row channels and 18 source branch tools. Source sharp miter interim (actual R1 MID_CAP body edge source feature fails OCC), not original exact R1 finish. Source measured left outer terminal x−160 and source center nominal U joining x−59.2 explicit native source-informed controls. No original shape consumed as operative CAD, no discarded solids, no mesh repair.

Original source left route asymmetric: source Sketch46 diagonal 6×4 then drop10, diameter2 trunk z.9, branch diameter2×7 z.8, native source key poses/handedness. Source row0/1 and top repeated true native source intersection generates tiny lower material artifacts absent in original geometry. Native explicit source-informed floor corrections:

1. Source trunk elbow x−100 at row y14/33/52: radius1 floor chord .4358899 to chord at explicit .075mm floor allowance .5651327, native pre-cut; original owner raw reference samples 567/567 absent each row, local actual native removed .0001424217mm³ and restores intended 3 cropped solids (previous extra detached .00000914037mm³). True source R1 edge and round proxy fail/retain fragment; no component deletion.
2. Source branch x−101.33,z.8 and trunk x−100,z.9 parallel mouth, analytical lower intersection z=.10692964765. Source original left+center owner raw parity along gap retains near-entry original web (top first y52.61..52.7596); explicitly preserve first .25mm source y interval, continuation only thereafter. Actual top native local fragment .03535668188≈global .03535668395mm³ exact cutter coverage prior real CAD pre-cut. Center owner exact BRep independent separately confirmed absence on its clipped owner region. Original left owner assembly BRep validity not certified; left source original raw owner audit no odd parity on gap. Native actual final top serial chronology verified.
3. Middle/bottom source adjacent previous-row pinky socket inner wall x−137.5 (Socket right9, wall .5), trunk x−138,z.9 floor chord x−137.56411; exact crossing upper height .0339745962, source socket inner R.5 rounded-entry y range included (middle31.08..33, bottom12.08..14). Original owner raw sample all1421/1421 absent each source region, no odd parity. Actual middle native local fragment .001396612492≈global .001396612503, entire source-defined corner-inclusive pre-cut coverage exact; no arbitrary fragment deletion. Source native middle/bottom combined raw cuts now one valid body each.

Actual all-three left final native one valid solid291789.006207mm³; direct raw776418 triangles /387969 vertices, zero degenerate/boundary/nonmanifold/winding, one connected component. Exact each source tool z≤1.9000001, all source marker/upper-protected tool intersections0. Actual full left thin upper native slab before1201.246975980/after1201.246976920mm³ Δ9.398e−7 numeric. Geometric bridge-roof normal screen1452.048mm² near-horizontal inherited source switch roofs, not slicer/hardware validation. Adjacent row cavity contacts original source-informed, physical electrical/terminal/bend/install isolation remains unverified. Left thumb stack tools independently exist, not cut as part of this stage.

## Reproduce

Requires Python CadQuery2.7/OCP, NumPy/SciPy for source QC. Supply prior **source-generated** native left case, never original reference geometry:

```
python -m unittest test_left_rows_source.py
python build_left_regular_rows.py --input-native-case /path/to/left-rim-chamfer-v1.step --out /tmp/left-rows
python audit_raw_stl.py /tmp/left-rows/left-all-regular-miter-all-source-floor.stl
python print_geometry.py /tmp/left-rows/left-all-regular-miter-all-source-floor.stl /tmp/left-rows/support.json
```

Source developer diagnostic scripts in `wiring-native/` preserve original build/checkpoint chronology; external original owner QC only with explicit authorized input CLI, e.g. `python wiring-native/left_adjacent_socket_floor_relief.py --include-socket-corner --reference-left-stl /path/to/authorized-left.stl --reference-center-stl /path/to/authorized-center.stl`. Native generation never requires original reference. Reports numeric only; no original or generated STEP/STL/mesh binaries tracked.
