# Reproduce the native review

Use a clean checkout of the exact reviewed integration revision and Python 3.12.13 on Linux x86-64. The build uses the existing native proof sources, CadQuery and a C++17 compiler. For joined42 optional view generation requires the DejaVu fonts used in the canonical renderer.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r cad/v22/swarm-review/requirements-linux-py312.txt
sha256sum --check --strict --quiet cad/v22/overnight-component-contract/SHA256SUMS
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B \
  cad/v22/swarm-review/build_product.py calibration --output review/calibration --scratch scratch/calibration
(cd review/calibration && sha256sum --check --strict SHA256SUMS)
```

Select `joined42`, `joined36-compact`, `joined36-narrow` or `macro15` in the same command. Each job records its commands, direct native output, independent raw and BRep screens, producer proof and exact input identity. The GitHub Actions workflow also supports a smoke-only run. See the artifact manifest for known limitations and the exact dependency list. No private reference file is needed for these native builds.
