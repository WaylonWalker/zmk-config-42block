# Dec 26 — native right three regular row reconstruction

**Accepted bounded CAD stage, not final production release.** Actual recovered source-native right case, all 21 V9a key negatives, native thumb anti-spike and vertical fillet corrections, original 1mm upper keywell rim. Then actual three regular native source-axis sharp-miter wire paths, 18 branch tools, source-informed analytic mouth openings and independently measured final cylinder endpoint controls. Never imported original STEP or mesh as an operative CAD solid. Source original archive used only as independent analytic/section audit.

- Original FeatureScript Sketch43 / Sweep16 / Transform40–41 and row pattern: native Ø2 trunk z=.9, branch Ø2×7 z=.8, exact named pitch19/staggers/key coordinates, native analytic path. Source R1 **body MID_CAP_EDGE fillet**, not centerline fillet, is unresolved. Native round sweep topology failed (spherical elbow poles), and exact local raw tests ranked sharp miter closest to original sampled contours; explicitly interim source-axis sharp miter, not 10/10 source reproduction. Source endpoint original cylinder extents x173.2,175.489492811491,179.72; middle/top are explicit source-measured terminal control beyond nominal six-pitch sketch, not independently recovered FS terminal features. Other original final cavity near terminal unresolved.
- Right K2/K8/K14 analytic mouth continuation where true source Ø2 cylinders nearly touch lower floor, maximum Z .093946mm, original lower sections independently 0 of54 material samples for every repeated mouth. Explicit native analytic relief feature approximation, not deletion of detached fragments. No mesh weld or repair.
- Final actual native one valid solid; raw 758810 triangles /379157 exact vertices, **0 degenerate, boundary, nonmanifold, winding conflicts**, one component. Actual all-row thin protected native BRep slab z2.15–2.30 before1103.047510193/after1103.047510090mm³ Δ−1.03e−7 numeric. Every native cut tool z≤1.9000001, exact z≥2.1 / all21 Ø.05 marker tool intersections zero. Top local noncoplanar crossing screen 150686 triangles, 940970 directed candidate pairs, 0; excludes shared-vertex/coplanar, not whole final all-row strict check or Sculta. Geometric support screen near-horizontal1447.277mm² (inherited switch roof bridges + tube apex), not physical slicer/fit proof.
- Historical firmware-derived logical 16 nets: 4 row GPIO, 12 col GPIO; mapping source archived firmware overlay/keymap, inferred physical key labels; physical terminal/pad/insulated wire clearance/electrical isolation remain unverified. Native original source path intentionally contacts adjacent row cavities (report explicit), no silent reroute. Guide rail continuity prior actual native V9a proof, source additional straight column cylinder FS suppressed. Left, thumb and center return work independent.

## Reproduce
Requires Python with CadQuery 2.7 / OCP, NumPy/SciPy and Matplotlib for audits. First generate native case baseline from earlier `../dec25-swarm/case-full-42` / corrected cap rim stage, then supply **native source-generated right-rim-chamfer-v1.step**, not original reference, as explicit CLI input:

```
python -m unittest test_right_rows_params.py
python build_regular_rows.py --input-native-case /path/to/right-rim-chamfer-v1.step --out /tmp/right-rows
python audit_raw_stl.py /tmp/right-rows/right-all-regular-miter.stl
python print_geometry.py /tmp/right-rows/right-all-regular-miter.stl /tmp/right-rows/support.json
```

`wiring-native/` contains the exact authored stage generator and standalone evidence scripts with their original development workspace relative path assumptions; `build_regular_rows.py` is portable input/output wrapper replicating audited operation order. `reports/` holds numerical measurements and source audit evidence only; no original or generated binary geometry is tracked here. Independent source archive probes require authorized original archive outside Git, are QC only, and are not required to generate current CAD. This stage source and audits can be merged without adding actual STEP/STL binaries or source original protected geometry.

### Optional independent evidence diagnostics (private reference inputs never tracked)

The diagnostic scripts accept explicit input paths, separate from native generation. Provide only authorized local reference files extracted separately by the user; nothing is fetched or embedded.

```
python wiring-native/source_junction_probe.py --reference-stl /path/to/reference.stl --out /tmp/reference-qc
python wiring-native/right_rows_source_probe.py --reference-stl /path/to/reference.stl --out /tmp/reference-qc
python wiring-native/endpoint_axis_audit.py --reference-cylinder-json /path/to/reference-cylinder-evidence.json --out /tmp/reference-qc
python wiring-native/firmware_mapping_audit.py --reference-netlist-json /path/to/reference-logical-netlist.json --out /tmp/reference-qc
python wiring-native/junction_section_audit.py --reference-stl /path/to/reference.stl --native-before-stl /path/to/native-before.stl --native-after-stl /path/to/native-after.stl --out /tmp/reference-qc
python wiring-native/row_elbow_compare.py --reference-stl /path/to/reference.stl --native-crop-dir /path/to/native-crops --out /tmp/reference-qc
```

These tools compare source geometry/report evidence for independent QC only. They are not required for, and do not take part in, native generation.
