# Native DFM geometry QA (engineering screen, not print release)

Source-only extension of `../dec26-draw-in-coupon/layer_screen.py` and the existing T3 raw STL and support-gap G-code checks. This checker leaves every input triangle unchanged. It accepts original binary STL in its explicitly declared print pose, calls `../swarm-validation/raw_check.py` (which uses `../overnight-mesh-qa/audit_stl.py`), computes raw face-angle and A1 bed-envelope metrics, then uses the original VTK occupancy method in bounded chunks. A raw topology pass is a prerequisite, not a manufacturing pass.

## Run from a checkout

Python 3.12, pinned project CAD environment. Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, VTK 9.3.1, CadQuery 2.7.0. The independent validator and its sibling mesh QA must be from the same reviewed checkout.

```sh
python -m pip install -r cad/v22/dec26-dfm-qa/requirements.txt
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VTK_SMP_MAX_THREADS=1 \
  python -B cad/v22/dec26-dfm-qa/layer_support_qa.py case-PRINT.stl \
    --orientation z-up --expected-components 1 \
    --material 'Bambu PLA Basic' --nozzle .4 --xy .14 \
    --layer .2 --bed 256 256 256 --bed-margin 5 --output case-dfm.json
python -B -m unittest discover -s cad/v22/dec26-dfm-qa -v
```

For a small coupon, use `--xy .05 --layer .2 --layer .08`. Finer layer height alone is not guaranteed improvement. Use `--expected-components 3` for an intentionally separate case-plus-two-supports raw container, and preserve its print placement. The support accessory has a positive air gap, so the combined previous-layer screen does **not** treat the support across that gap as bonded material. The independent co-print replay below reports an explicit contact projection instead.

- Exit 0: screen completed with either no detected risk or geometry review required. The JSON status and numerical results tell which.
- Exit 1: invalid raw topology, nominal bed/orientation failure or sampled robust floating section; optional `--fail-on-review` also rejects all unresolved or bridge-candidate review statuses.
- Exit 2: input/dependency/resource execution blocked. Explicitly choose a coarser grid or larger `--max-layer-cells` / `--max-total-cells` if appropriate; no silent fallback. `--orientation z-up` is required and no transform, scaling, mesh repair or Z translation is performed.

The nominal bed is 256 × 256 × 256 mm; the screen allows XY translation only and optional rectangular margins such as 5 mm for a brim. Toolhead exclusions, multi-part placement, edge texture and adhesion still need the actual slicer. The owner must confirm the actual filament, extrusion width, flow, wall count and first-layer compensation; the `--material` and `--nozzle` fields are labels, not a calibrated material model.

## Reading the report

- At 45° from vertical and 0.2 mm layers, nominal permissible XY advance is 0.2 mm. The old V2 nominal distance screen is reproduced, plus a separate `sqrt(2) × XY sampling` uncertainty band. `robust` means beyond this band, not a measured tolerance or a printer pass. Report physical bbox, areas, growth and down-facing raw face angles in actual print pose.
- `section_islands` are 4-connected current cross-section components with no XY overlap on the previous sampled layer; `robust` also requires nearest prior-layer distance beyond the angle plus uncertainty band. An empty previous layer is explicitly handled, not skipped. These are diagnostic candidates; microfeatures smaller than the sampling grid MUST be refined before deciding whether they are present. V9a Ø0.05 mm intentional marker is never modified or enlarged. `thin_core_islands_diagnostic` erodes sampled connections below nominal 0.42 mm with the existing geometry untouched; its results prevent relying on marker-width connections structurally, but are not an exact wall or strength calculation.
- `xy_bridge_candidate` requires a continuous current material run across an unsupported interval, previous-layer support on both ends, at least 0.42 mm contiguous anchor plus a non-thin anchored core. Default screening length limit is 20 mm, an explicit conservative engineering review input, not demonstrated material capacity. It tests X/Y only; diagonal bridge paths may exist, and a candidate is not actual bridge direction, flow or sag. `robust_unresolved_area` is robust risk not accounted for by these candidate runs.
- Report `status=screen_no_detected_risk` does not grant a manufacturing release. All statuses are engineering screening only. Section and surface checks cannot establish print adhesion, force, infill, first-layer foot, thin-wall path preservation, material creep, or physical fits.

## Repeatable localized finer replay

Do not clip or rebuild the native mesh to check a small suspected island. Reuse its matching full-model raw-validated report, use a focus ROI with sufficient margin to include surrounding predecessor geometry, and sample the unchanged whole mesh in that ROI. Ignore any edge-touching or distance-unbounded result.

```sh
python -B cad/v22/dec26-dfm-qa/focus_island_replay.py case-PRINT.stl \
 --full-report case-dfm.json --roi -15 -82 7 -69 --top-z 1.8 \
 --xy .025 --layer .2 --output focus.json
```

## Exact native Macro15 V3 co-print compatibility and gap projection

The old full direct-board cold CI package (`51899193672`, artifact `17892973509`) contains only case, cover and battery door. The separate V3 support archive contains original STEP and raw STL matched to its recorded hashes. Reuse the actual native support archive and cold `case.step`, `case-PRINT.stl`, `proof.json`; no reference-model import or source change is made.

```sh
python -B cad/v22/dec26-dfm-qa/coprint_support_replay.py \
 --case-step case.step --case-stl case-PRINT.stl --case-proof proof.json \
 --full-report case-dfm.json --support-zip macro15-removable-supports-v3-native.zip \
 --validation-dir cad/v22/swarm-validation --output coprint-dfm.json
```

The exact local body crop encloses each support footprint plus 3 mm margin. It measures native material overlap, positive gap and straight downward extraction sweep. Original support and print-case STL facets are temporarily placed in one three-component container and independently raw-audited. The source supports are base-anchored vertical H rails, ties and wings, so downward footprint extrusion plus the original geometry covers their extraction sweep. Next, at the authored three roof heights, predecessor body support plus the support top sampled one designed gap below is projected in XY. This is a separately labelled **hypothetical contact projection**, not a claim that the gap disappears physically. It reports remaining robust risk and bridge candidates. Positive gap, support-off printed path, cool-down/removal and actual untouched battery space must all be confirmed physically.

## Per-part FDM checklist

| Part | Exact native design and checks before printing |
|---|---|
| Joined 42/36/54 and standalone splits | Keep real R15 corner/R20 wrist and 4 mm top bevel + R2 transitions, 1 mm inner well chamfer; standalone split uses R8 finger region and protected inside wall. Confirm every delivered print-oriented STEP/STL has matching raw checks, bed fit and layer support. Add rounded internal wire route junctions outside frozen seat/marker guards; existing right/left miter scripts explicitly lack full edge finishing. Verify minimum ligaments in actual native BRep sections around keys, seam and hardware; no blanket edge fillet or dummy added material. |
| Integral M4 registration | Preserve short supported chamfers and separated load-bearing datums. Check pre/post seating, intended contact and interference/pose tests; nominal single screw and insert only. Add supported root radii, entry lead-ins and actual minimum stock guards; check the insert supplier hole/length and full usable blind relief. Generic SPIROL recommendation is insert length + two thread pitches; no universal M4 torque. Measure actual print, no extra hardware. Shim/file only localized measured correction. |
| Cover and battery hatch | Preserve the specified Ø7.5 cylindrical cap-head recess, .4 × 45° lead-in, flat bearing and actual M4 head clearance; abrupt diameter change creates the 1.5 mm radial unsupported seat. Verify G-code and physical flat bearing. Broad candidate plate is 3 mm, hatch is 2 mm; sharp 0.01 mm broad plate seam needs measured tolerance/first-layer relief, not a claimed 2 mm cover. Keep real boss root fillets and paired receiving clearance. |
| Macro15/Macro9 body and service | Exact 45° peaked channels and crown/ceiling transitions; check local full-depth junctions, screw and controller ligaments, actual min wall area, no knife edge or raw marker used as bridge. Macro15 battery/nRF spans require deliberate co-print support or verified actual bridge. Macro9 USB has 16 mm flat crown, wireless upper lacks explicit outer/rim top chamfer; test the actual generated parts. |
| Wires, hotswap and diodes | Keep owner-proven V9a socket negative. Measure actual wire OD, threading, solder access and retention. Test proposed enclosed 1.5 mm teardrop separately first; 0.45 mm separator is only ~2.25 layers at 0.2 mm and must be inspected in slice and physical part. Check access windows, first-layer foot, real routing and hardware clearances. Never modify frozen seat geometry based on raster aliases alone. |
| Removable printed supports | Positive native gap and no body intersection, extraction swept clearance and real roof contact witness. Preserve independent shell orientation; no auto-arrange, no added permanent hardware. Verify exact nominal co-print gap discretization via actual per-profile G-code and remove every printed support before electronics. |

For vertical edges and accessible upward surfaces, purposeful native fillets reduce stress; for bed-facing edges and inverted openings, use supported chamfers rather than overhanging underside fillets. As a starting engineering target—not universal strength spec—at least three continuous extrusion paths (~1.2–1.35 mm at 0.4 mm nozzle) for noncritical walls; reinforce loaded insert bosses with ≥4 paths and local ≥50% infill where the actual geometry permits. Inspect feature-level sections and slicer paths because raw mesh topology and whole-part raster do not prove this. Keep the user's original clearance, dimensions and datum authority; use measured A1 XY hole/contour and elephant-foot settings rather than global scale or arbitrary offsets.

## Actual slicer / physical gate

No installed Bambu Studio, OrcaSlicer or PrusaSlicer executable was found in the review environment. Do not infer a G-code pass. Use Bambu Studio on the intended A1 0.4 mm nozzle, 0.2 mm Standard / actual filament, supports off for intended calibrated co-print, flat orientation and preserved support object positions. Record full saved process/filament settings and slicer version, inspect floating-region warnings, actual bridge direction/anchor/length, thin wall and marker omission, counterbore seat, fit/elephant foot, and export the sliced 3MF. The existing `../overnight-slice-checks/support_gap_layers.py` measures actual native support-gap G-code for its three dedicated coupons; no duplicate parser needed:

```sh
python -B cad/v22/overnight-slice-checks/support_gap_layers.py 0p15.3mf 0p2.3mf 0p25.3mf
```

Prior actual A1 PLA Basic 0.2 mm slice gave the same 0.20 mm gap for all 0.15/0.20/0.25 nominal models; 0.08 mm gave 0.16/0.24/0.32. These are toolpath heights, not fused/cleanly removable proof. Print the local fit plate, alignment, wire and support gaps using the same real settings, check physical sag, fusing, engagement, fit, seam step, wire insertion, and repeat assembly before a full case.

Primary references: [Bambu A1 technical data](https://store.bblcdn.com/s7/default/be1cfa84d0bd42dfb72d44cd16c1c907/A1_Spec_EN_1214.pdf), [Bambu PLA Basic technical data](https://store.bblcdn.com/s1/default/58b85d0f3db94878854a28fdb8a0006e/Bambu_PLA_Basic_Technical_Data_Sheet.pdf), [Prusa FDM modeling guidance](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135), [SPIROL printed insert design research](https://www.spirol.com/resources/white-papers/how-to-select-a-threaded-insert-for-your-3d-printed-assembly/), [experimental FDM insert pull-out study](https://www.mdpi.com/2504-4494/7/1/42). Manufacturer bridge limits are lab material benchmarks, not product release criteria.
