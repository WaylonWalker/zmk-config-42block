# Regular row: native internal R1-style corner test

One isolated original top-row junction; not a full-body change.

The earlier source grid retains straight Ø2 mm mitered channels. A prior
source-reference audit found rounded *centerline* sweeps worse than the
miter; that approach also risks filling the original wire void. This
successor leaves the existing straight source centers, openings and wire
passage intact. A genuinely native separate local cutter removes the
protruding solid inside-corner tip at X116.2, Y56.0, using tangent R1
plan-section arcs and a controlled taper that closes inside the old passage
before its roof. Radius, section stations, center and overlap are editable.

## Verified nominal coupon

- Two actual V9a source-negative key seats at X108/Y46 and X127/Y42, 19 mm
  pitch with original stagger. The coupon recreates source top-row path,
  both adjacent branches and the original analytic mouth relief. It is not
  a crop of an original reference STEP.
- Baseline raw STL 72,776 triangles; R1-style ruled native successor 74,434.
  Both valid single native solids with no zero-area, duplicate, nonmanifold,
  boundary or winding defects and one mesh component.
- Actual removal .262913 mm³; native signed body delta .262920 mm³;
  added material 0. Actual changed solid at least 3.1584 and 3.9812 mm
  from the two source negative voids. New material removal max Z1.6412.
- Protected key footprint and above-Z2.1 guards zero. Both original
  topology-only Ø0.05 mm markers exactly retained.
- Complete source row and both branches using conservative Ø1.3 mm Z.65
  wires, and nominal bare Ø.511 copper, all clear both old/new bodies.
  No terminal/diode pocket changes; their actual physical solder fit
  remains unverified.
- Upright .05 mm XY/.2 mm layer screen retains existing maximum bounded
  span 15.6 mm, zero unbounded XY patches; new small two-sided area .065
  mm² at Z1.5, span 3.55 mm. Near-horizontal raw area unchanged.
  Actual printing or slicing not certified.

The full generic native R1 body fillet was also tried; it is a real valid
single BRep removing about .264 mm³, but direct and STEP-reparsed raw
meshing creates one zero-area/boundary/nonmanifold singularity at source
roof apex Z1.9. Smaller full radii also failed. The separate native
roof-preserving loft is a deliberate DFM feature, not mesh cleanup and not
an exact recovery of the original Onshape R1 surface. Original source row,
V9a and all other corners remain frozen.

## Rebuild

CadQuery 2.7, NumPy, SciPy and Matplotlib. Use a fresh output directory.

    python source/build_coupon.py --out proof
    python source/local_audit.py proof
    python source/render.py proof

Source dimensions: full source branch feat/ticklemykeys-swarm-integration,
recovery merge 0989d33044b78c8971b11deb6ee480182a7f092d. Source row
cad/v22/dec26-right-rows/wiring-native/row_route_native.py blob
351a5f66a87060a4e10950c2f9a6f27e76fb668f, native branch right_regular_miter_all.py
52503632c5c0b296b1a57eadf2cc0afb85275dda, analytic mouth
source_mouth_relief.py 3d9b3b579492d67b23ee5496b6526aa84d979bfe, layout
layout_exact.py 2c06c6daef03d4635fbb85d3e6b5a3937b15d140. Original
reference section audit JSON copied solely as evidence, not used by CAD.
Exact source V9a modules are included unchanged.

Independent delivered STEP local signed removal .262913234 mm³, local
added 0; exact source body volume difference .262917622 mm³. The separate
editable radius test changes only the parameter from 1.0 to 0.8 mm:
native material removed changes .262917757 → .162177271 mm³, raw triangles
74,434 → 74,410, both valid single solids with all topology errors zero.
This is a real dimension-driven feature edit, not a fixed copied surface.
