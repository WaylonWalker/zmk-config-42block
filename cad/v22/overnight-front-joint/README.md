# Joined42 right front taper check

This local diagnostic replays the tracked global-X taper at the corrected right screw axis, world X 41.3272710183 mm, Y −14 mm, seat Z 5.5 mm. It starts from the canonical joined42 full-lower native BReps at `7943b6cb7523f977fca008e6e2e74c3a9dc71219`. The source checkpoint for the audit is `5c06cf089713b10c841704bac0fe0024cbde993d`. The checker verifies the center and right STEP files against the gallery manifest before using them.

The local replay applies the authored battery corridor, transverse groove, access and route tools where they intersect the joined42 region. It uses the tracked taper profile and wire tiles, the documented key 21 cap protection, and the existing nominal M4×8 feature dimensions. The generated complete functional source bodies, original taper result, and its ownership and protection helpers are required to certify that exact historic stage. The generic taper fit coupon remains a separate calibration artifact.

The battery-wall check uses OCC distance extrema and positive common volume against the authored Sketch32/33 diagonal Sweep9. It checks the original seam, actual material removed for tapered clearance, and existing material removed by hardware cuts. Zero positive common can occur at contact, so the acceptance floor remains **0.43364 mm**. The checker also measures missing bearing and insert material, nominal screw and driver clearance, pre-assembly right heater clearance, and screw fit at the seated Y offsets. It tests actual removed material against nine guards at each of the 42 source key poses. The motion check samples 12 outward X offsets for each of −0.15, 0, and +0.15 mm Y at fixed Z. The raw topology audit uses direct local tessellation and the STEP audit reloads both local parts. Cover access, continuous movement, the other station, assembly outside the region and physical tests are outside this check.

Run with Python 3.12 and CadQuery 2.7.0. Set `JOINED42` to the extracted gallery artifact directory containing `manifest.json`, `center-full-lower.step`, and `right-full-lower.step`. Set `OUT` to a new private directory.

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s cad/v22/overnight-front-joint -v
PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python -u cad/v22/overnight-front-joint/check_front_joint.py \
  --joined42 "$JOINED42" --out "$OUT"
```

Exit 2 means the check ran and at least one measured gate failed. The output directory contains the JSON report, native witnesses, and raw diagnostic meshes.
