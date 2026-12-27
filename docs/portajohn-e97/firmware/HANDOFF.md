# Firmware workstream handoff

Implementation payload commit: `2b45e3d98b1270756c619726ee7e0314e9149926` (base `e97e3485e274074e3a7dd338a504ae193193461f`). This handoff is a follow-up commit so the implementation SHA remains independently identifiable.

## Implemented

- Added five product shield/build targets for the known `nice_nano/nrf52840/zmk` controller: 42block 42-key, Porta John 42-key, Ironhorse central/View 51-position split, and Macro15 15-key.
- Added generic product keymaps with 42, 51, and 15 bindings, plus a matrix runner and reproducibility documentation.
- Existing personal `config/42block.*`, `config/portajohn.*`, and `config/ironhorse.*` files were unchanged in the implementation payload.

## Evidence so far

- `python3 product/portajohn-e97/firmware/build_matrix.py --check-only` — passed: five unique targets, 108 key bindings and 108 underlying physical transform positions.
- `python3 -m unittest discover -s tests` — passed: one repository test.
- Firmware builds — pending. The pinned ZMK west workspace is still updating inside a temporary official build-container workspace.
- Simulator mapping and physical switch/controller validation — not run.

## Reproduce firmware builds

The official `zmkfirmware/zmk-build-arm:stable` image pulled to manifest `sha256:ca4978c179533772d3a77296bc628f8a3ae1ed75ee1cc8b411570f9810fd821e`. West resolves this repo's pinned ZMK revision `904c9aec8822d79149d42c8a9a77e8828eb08f5a` and its imported pinned modules.

In the container, copy the current `config/` directory to a temporary west workspace's `config/`, run `west init -l config && west update`, then run:

```sh
python3 product/portajohn-e97/firmware/build_matrix.py --workspace /path/to/west-workspace --output /path/to/build-output
```

The build runner records per-target commands and logs plus `results.json`. The full matrix is five targets; clean/pristine builds are used.

## Remaining work

1. Finish west dependency update and run all five firmware builds.
2. Save build results/log evidence under `docs/portajohn-e97/firmware/` and update `RESULTS.md`.
3. Run final assertions and record the final commit and remote SHA here or in a follow-up handoff.
4. Keep simulator and physical validation marked pending until separately performed. No speculative mechanical claims are part of this firmware scope.
