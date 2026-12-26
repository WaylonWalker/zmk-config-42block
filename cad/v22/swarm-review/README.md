# Native engineering review

This is the separate TickleMyKeys engineering review pipeline, not the canonical
gallery or firmware build. It produces source-native review evidence for five
explicit targets: `joined42`, `joined36-compact` (289 mm), `joined36-narrow`
(322 mm), `macro15` and `calibration`. The standalone split/54 and Macro9
design studies are not these full-product review targets.

## Reproduce locally

Use a clean checkout at the intended source revision. CI uses Linux x86-64,
Python 3.12.13 and its exact pinned dependencies. For a small source-native
physical fit kit review:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r cad/v22/swarm-review/requirements-linux-py312.txt
python -m pip check
python -B -m unittest discover -s cad/v22/swarm-validation -v
python -B -m unittest discover -s cad/v22/swarm-review -p 'test_*.py' -v
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B \
  cad/v22/swarm-review/build_product.py calibration \
  --output review/calibration --scratch scratch/calibration
python -B cad/v22/swarm-validation/validate.py closure \
  review/calibration review/calibration/SHA256SUMS
```

Substitute another target only if you want its longer source rebuild. Output
and scratch directories must be new. The builder records source revision,
run ID, actual commands, expected model inventory, producer proof, independent
validation reports and exact SHA-256 payload inventory. Independent review code
hashes are also bound and rechecked at index time. Actual CI-run artifacts reject
dirty tracked source; local scratch QA uses run ID 0 and records dirty-source
status explicitly. It writes the independent
package-closure result outside the closed payload at
`scratch/<target>/package-closure.json`.

## Gates and outcome

1. Source-only native generation and producer-specific geometry guards.
2. Explicit model inventory and counts. Most body files are one solid/component;
   calibration plates are deliberately 5 and 2 solids/components, each support
   gap co-print is 2 components. Print/installed visualization STLs may
   intentionally have no corresponding STEP; required native pairs cannot be omitted.
3. Standalone independent STEP validation on every expected STEP: import, valid
   solid-only BRep, closed shells, positive volumes, re-export/re-import, matching
   solid count, bounds and volumes within the independent validator's documented
   tolerances. No relaxed tolerance.
4. Standalone independent raw binary STL on every expected STL: actual file hash,
   edge/vertex-link topology, components, zero area, finite normals and positive
   signed volume. Existing vector raw topology and normal screen is supplemental.
   A well-formed STL above the independent reader's published 1,000,000-facet
   limit can be **partial / unverified** only if the supplemental vector raw
   screen passed its actual expected count. It is not an independent pass.
   A wrong count, defect, malformed input, dependency error or timeout fails.
5. Independent exact closure against SHA256SUMS. The inventory is bound to
   the current source/run manifest and checked again on the incoming artifact.
   Closure is integrity checking, not proof of physical/reference fidelity.

See [standalone validator](../swarm-validation/README.md) for limits.
Those gates do not establish global mesh intersections, exact STEP/STL material
equivalence, assembly/physical fit, print success, or comparison with unavailable
private reference geometry. Sculta strict remains separate.

## CI artifacts and galleries

Run [engineering review](../../../.github/workflows/ticklemykeys-swarm-review.yml)
via workflow dispatch with one target, `all` or `smoke`. A dependency-ready
job runs independent validator and review contract unit tests before product
jobs. The index uses the exact requested target list from the smoke job,
not just whichever artifacts arrived. It records verified, partial, failed,
missing or invalid for every requested target, plus unexpected payloads.
`VALIDATION-SUMMARY.json` reports the expected, independently verified and
other counts. A separate completeness gate fails an incomplete requested run
*after* the index and available diagnostics are retained.

Only independently verified rendered targets may update the separate T3
integration gallery, and only when the workflow runs on the T3 branch.
A verified calibration kit has no gallery render. Partial or absent products
do not update a gallery entry; the canonical gallery is untouched.
Actions evidence links expire and may require sign-in. There is no permanent
release or automatically published production STL in this review.

## Local visual bench

This pipeline does not deploy the local configurator. The tracked V4 family
bench is under `cad/v22/dec26-configurator-compact-candidate`.
When the separate V5 source checkpoint is applied, run from
`cad/v22/dec26-configurator-v5` with the existing V4 pinned requirements and
`python server.py`, then open `http://127.0.0.1:8765`.
Fast preview uses actual native meshes; Studio uses actual native CAD in
Blender Cycles. Current per-model scope is visible in the interface:
upper-well and provisional cap placements, not full lower/hardware/print
release. A native build is distinct from a fast preview. The V5 local test
evidence includes real HTTP/native render/depth tests; a real browser
screenshot was not verified in the review environment.
