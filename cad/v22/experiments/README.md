# Porta John v22 standard cap — fidelity checkpoint (review only)
Generated from native CAD, with no STEP imports or original solid reuse in the generator. The measured outer profile stations are still hardcoded. Compared against the owner's original 72-face STEP, using independent sampling and section rasterization.
 
## Result
| Metric | v17 | v22 shell09 |
|---|---:|---:|
| Worst directed sampled surface max (100k samples/direction) | 0.3374 mm | 0.0560 mm |
| Worst directed sampled p95 | 0.0472 mm | 0.0354 mm |
| Exact B-rep bounds difference | 0.0314 mm | 0.0314 mm |
| Adaptive B-rep volume delta | -0.618% | -0.106% |
| Closed triangle-mesh signed volume delta | -0.023% | +0.533% |
| Voxelized symmetric material difference, 0.05 mm grid | 17.83 mm³ | 11.29 mm³ |

The prior 7.8% default OCP volume discrepancy was an unreliable numerical integration result for the original, not demonstrated excess material. Default original volume is 1005.05 mm³, adaptive is 1090.19 mm³, mesh is 1082.19 mm³. The latter methods differ themselves by 0.74%, so this is not an exact analytic certificate.

Native 2 mm shell, 1 mm inner rim blend, 1 mm outer top blend, 0.9 mm bottom blend, boss and MX cross cut. Original FeatureScript's bottom edge blend is 1 mm; simultaneous 1 mm bottom fillet failed in this kernel. 0.9 mm is an explicit approximation. All native feature operations checked valid. Changing nominal cross width 1.42 to 1.52 mm cleanly regenerated a valid body and measured 1.41999989 to 1.51999990 mm at the mid-arm section.

## Gate status
- Geometry: sampled p95/max, adaptive/mesh volume and exact bbox within thresholds. Not an exact Hausdorff certificate.
- Sampled facet normals: p95 6.10° (target ≤5°), max 15.33° away from sharp edges (target ≤15°). Fails/gap unresolved. Finer analytic normal test needed; do not relabel pass.
- Raw STL has two exactly duplicated-vertex, zero-area triangles at sphere poles. No geometry was moved or filled; the separately labeled nonzero review STL omits only those two zero-area records. Audited nonzero export: one component, zero duplicate/degenerate triangles, zero boundary/nonmanifold/winding-edge errors, zero detected noncoplanar interior crossings. This independent audit excludes shared-vertex and coplanar cases, not a complete strict certificate.
- Sculta 0.4.6 strict validation not run (binary not available); physical MX fit not tested.
- Saddle remains earlier v17/v18 review geometry, not requalified. Cap work is paused at this checkpoint. Preserve gate state.
 
## Repro
Requires CadQuery/OCP, NumPy, SciPy, VTK, Matplotlib. Run in a clean folder:
```
python standard_shell_v22.py standard-v22-shell09.step 1 .9 1.42
python standard_shell_v22.py standard-v22-shell09-wide.step 1 .9 1.52
python parameter_test.py
python compare_caps.py /local/original/mx-cap-non-print.step standard-v22-shell09.step shell09-comparison.json
python export_review.py standard-v22-shell09.step raw.stl nonzero.stl
python stl_check.py nonzero.stl stl-zero-filter-audit.json
python normal_check.py /local/original/mx-cap-non-print.step standard-v22-shell09.step normals.json
```
Source original intentionally not included. The independent comparison requires the owner's exact archived reference.
 
## Next focus
Rebuild original switch-seat negative as a feature-driven tool, not using its original STEP as an operative cut. Demonstrate one seat, multiple parameter edits, then 21 seats with a genuine case construction. No public repo changes in this private checkpoint.
