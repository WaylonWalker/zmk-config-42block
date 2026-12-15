# Porta John v4 — strict-mode review patch

Apply to the previous porta-john-v3 project. Existing native scripts are backed up; original STEP, meshes, traces and layout are untouched.

```sh
bash porta-v4-patch/apply.sh porta-john-v3
cd porta-john-v3
./review-build.sh
```

`./review-build.sh native` runs the six new native files individually. `./review-build.sh reference` checks all nine reference parts independently, so a bad right body cannot suppress the other outputs. Logs and tabular status are written under `out/`. Native Sculta is needed for local mesh imports. These scripts have not been executed with Sculta here; network access to obtain Sculta was unavailable. The existing original right-body import is known to fail strict mode.

## Changes

- Five native covers are each a single four-section loft, using the original corner axes, 1.5 mm bottom radius, 1 mm upper radius and 0.5 mm chamfer. Each has an independent watertight triangulated reference in `reference-preview/`. The right outer cover is asymmetric; it is not forced to a rectangle. Volume deviations are under 0.004%.
- The native electronics holder is a rounded/chamfered blank with a wedge, board recess, two retention slots and two stepped screw holes cut from it. An independent OCC implementation gives one valid solid; its STL is watertight. Its lower board entrance is simplified, and small slot-end chamfers are not duplicated. Volume agreement does not establish mating fit.
- The previous native center bridge remains experimental. The review script builds its original mesh-backed reference independently instead; the original center STEP is valid. This is not a native bridge fix.
- The original right body reference mesh is locally self-intersecting: three pairs of nonadjacent triangles were detected near the coordinates from Sculta. No geometry was silently modified, and no strict checks are disabled. The original STEP body also fails the independent OCC validity check. The current audit does not determine whether the intersections originate in CAD or tessellation. A local diagnosis is in `right-body-audit.json` and the PNG. Do not print this repaired reference assuming it has been certified.
- No new trace channels have been added. The previous 0.4 mm minimum wall routing coupon remains the tested baseline; the complete keyboard wall audit is outstanding.

## Independent validation

See `cover-validation.json`, `holder-validation.json`, and `right-body-audit.json`. Python regeneration/diagnostic scripts are included in `tools/` for optional review with CadQuery, NumPy, SciPy, Shapely, trimesh, VTK and Matplotlib. Pass the existing v3 project directory as their first argument. These are independent verification tools, not a requirement for the Sculta build.
