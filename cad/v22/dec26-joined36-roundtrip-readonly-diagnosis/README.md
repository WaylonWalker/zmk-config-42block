# Joined36 independent STEP roundtrip failure — read-only quality diagnosis

Run [51990844666](https://github.com/WaylonWalker/zmk-config-42block/actions/runs/51990844666), source a3aa6aeae28826c1612ba841fed81b34b90f6c67. Exact diagnostic artifact IDs 17928384501 (narrow, job [160749022773](https://github.com/WaylonWalker/zmk-config-42block/actions/runs/51990844666/job/160749022773)) and 17929412769 (compact, job [160749022810](https://github.com/WaylonWalker/zmk-config-42block/actions/runs/51990844666/job/160749022810)). Artifact SHA256 and report extracts in diagnostic-evidence.json; original diagnostics contain reports/logs but no STEP/STL bytes. No CAD generation/repair or gate modifications performed. GitHub compare confirms 484d introduced no changes to these producers, validator, review runner or workflow.

| Right STEP | Original import mm³ | Export/reimport mm³ | absolute delta mm³ | unchanged limit mm³ |
|---|---:|---:|---:|---:|
| narrow | 258456.499156645 | 258456.762026410 | 0.262869765 | 0.258456499 |
| compact | 258251.394600303 | 258251.658104227 | 0.263503924 | 0.258251395 |

Both original and roundtrip valid BRep, single solid, single closed shell, no reported issues, zero bounding-box delta and exact input SHA matches with OCCT 7.8.1.1.post1. Other five independent checks on each variant passed, including untouched right raw STL. Narrow left volume delta 0.019640984; compact left 0.019568900; centers near zero. The gate is real and red (1.017/1.020 ppm vs 1 ppm). It is **not evidence of an invalid solid or proven material discrepancy**. Numerical integration or exchange representation may explain it; exact material equivalence not established. No tolerance relaxation or release.

Both variant producers share the native side progression: stock seam/well, 18 placed native V9a negative cuts, preserved 0.05 marker witness, export/reload checkpoint 18, native rim. Compact alone adds the final shared route; narrow fails without it. Per-key right-side removal amounts agree closely across both variants, and native right rim removes 129.440811 mm³ in both. The family_proof.py placed() function rotates/translates the same asymmetric V9a cutter per hand (not a mirrored negative); right key intersections 9/14/thumb18 differ from corresponding left geometry. Those complex trimmed intersection faces and native right well/rim are triage candidates, not diagnosed root geometry. Initial published STEP parse agrees producer mass within ~1.3e-6 mm³ narrow and ~6.9e-5 compact; observed drift occurs at independent export/read.

The step_check.py measure_solid() calls BRepGProp.VolumeProperties_s without explicit Eps, while using geometric faces rather than triangulation. [OCCT BRepGProp reference](https://occt3d.com/dev/doc/refman/html/class_b_rep_g_prop.html) documents adaptive 2D integration overload with explicit Eps and error estimate. Controlled precise-integration comparison can distinguish quadrature variation from changed material; the existing report alone does not.

## Retain on next failed check (reviewer recommendation, not implemented)

From the original run's exact failing delivered right.step plus the exact exported STEP roundtrip bytes before temporary cleanup: preserve both in failed-job diagnostic artifact (generated source-native public-repo geometry only; no external/private inputs, credentials or files), with SHA256, source commit/digest, producer preparation manifest hash, input path, variant/right, dependency versions, original/default gate report and exact CLI. Do not change either byte sequence or rerender to represent equivalence. Also retain the native generated right-well STEP, native checkpoints 03/06/09/12/15/18, native rim-before/after, compact shared-route-after as practical, with source-native preparation and checkpoint hashes. These remain transient CI diagnostics rather than committed binaries. If only one pair can be retained, prioritize actual delivered right.step and exact roundtrip over intermediate files.

Compare both via current unchanged default comparator and separate diagnostic adaptive Eps sweep 1e-6/1e-8/1e-10, optionally Gauss-Kronrod; record volume, convergence, returned estimated error, BRep valid/closed-shell/count/bounds. Additional native mutual BRep material difference (both directions, no repair), face topology/trim/radius/edge tolerance and protected marker/fit witness. Preserve false original result regardless of diagnostic until independently reviewed. If converged mass and exact material checks demonstrate equivalence, improve measurement accuracy with regression (including known changed-material negative test), not the existing threshold. If true material changes remain, replay right-well→checkpoint 03/06/09/12/15/18→rim (compact last route) to identify first divergent feature. Do not modify V9a marker, mesh or fit artificially.

## Existing reproducible entry points (read-only source inventory)

Existing independent validator:

    python -B cad/v22/swarm-validation/validate.py step path/to/right.step --expected-solids 1 --sha256 THE_EXACT_SHA256
    python -B -m unittest discover -s cad/v22/swarm-validation -v
    python -B -m unittest discover -s cad/v22/swarm-review -p 'test_*.py' -v

Existing validation source: cad/v22/swarm-validation/step_check.py (read_step, write_step, inspect, measure_solid, delta, match_solids, audit; temporary roundtrip currently deleted), validate.py run_step CLI (pre/post SHA), test_validate.py (translated multisolids, extra nonsolid, wrong solid count, unreadable/wrong hash, solid matching, raw and closure tests). Default 0.0001 mm bounds, 0.001 mm³ absolute or 1e-6 relative volume threshold. Do not alter these.

Product workflow .github/workflows/ticklemykeys-swarm-review.yml invokes source-only product generation and independent checks; cad/v22/swarm-review/build_product.py validate_models/finish writes progress, fails on failed gate. The failure artifact already includes diagnostics/, review/*/logs/, review/*/validation/, work/*/**/proof.json; retain future generated FAILED STEP pairs under a distinct diagnostic subdirectory such as review/TARGET/validation/step-failure/ with exact hashes so existing failed-job artifact includes them (ensure no successful-package inventory contamination). Current artifacts include the reports but not failed STEP pairs.

    python -u -B cad/v22/swarm-review/build_product.py joined36-narrow --output review/joined36-narrow --scratch work/joined36-narrow
    python -u -B cad/v22/swarm-review/build_product.py joined36-compact --output review/joined36-compact --scratch work/joined36-compact

These are heavyweight source-only product entries; prefer remote CI when explicitly approved and do not run locally solely to create this note. Producers: cad/v22/dec26-joined-family-full-source-ci/joined_full_ci.py prepare/right narrow36 --output work/.../family and cad/v22/dec26-compact-full-source-ci/compact_full_ci.py prepare/right --output work/.../family. Use exact workflow Python/dependencies and source SHA, existing preparation manifests (source-generated/hash-bound), and compare sides. No diagnostic artifact code or validation changes implemented here.

Current status: exact reported failure explained; root cause and release remain blocked.
