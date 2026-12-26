# Reproduce the native engineering review

Use a clean checkout of the exact reviewed revision and Python 3.12.13 on Linux
x86-64 (CI's pinned runtime). CadQuery, the pinned independent OpenCascade
bindings, a C++17 compiler and existing source modules are used; joined42
view generation also requires DejaVu fonts.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r cad/v22/swarm-review/requirements-linux-py312.txt
python -m pip check
sha256sum --check --strict --quiet cad/v22/overnight-component-contract/SHA256SUMS
python -B -m unittest discover -s cad/v22/swarm-validation -v
python -B -m unittest discover -s cad/v22/swarm-review -p 'test_*.py' -v
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B \
  cad/v22/swarm-review/build_product.py calibration \
  --output review/calibration --scratch scratch/calibration
python -B cad/v22/swarm-validation/validate.py closure \
  review/calibration review/calibration/SHA256SUMS
```

Select `joined42`, `joined36-compact`, `joined36-narrow` or `macro15` for
their longer native rebuild. Every expected STEP receives a standalone
roundtrip check; each raw STL receives the independent untouched topology
check with its intended component count. The two grouped calibration plates
are 5 and 2 components; the three support-gap co-prints are each 2.
Meshes above the published 1,000,000-facet independent raw cap remain
unverified, even if the supplemental vector screen passed.

The product manifest binds the exact independent review code hashes and
rejects dirty tracked source for actual CI-run artifacts. Local scratch QA
(run ID 0) records dirty-source status, not a remote Actions result.

The CI consolidated index identifies all requested targets, including partial,
failed, missing and invalid. Incomplete requested review fails its separate
completeness gate; honest artifacts/diagnostics remain available. No private
reference geometry is needed for these native builds, and none of these checks
establish reference fidelity, physical fit or print success.

See [review implementation and limits](../../cad/v22/swarm-review/README.md).

The follow-up also supports `macro9-usb`, `macro9-wireless-modular`,
`battery-exit` and `configurator-coupon`. Macro9 assembly STEP covers the
nominal housing only, with world STLs for review and separately named
print-pose STLs. The configurator proof drives two real local HTTP jobs,
measures both exported meshes and native solids, and renders the 24 mm pitch
coupon in the product gallery. Both producers run headlessly from the checkout.
