# Firmware workstream handoff

Final implementation and evidence payload commit: `b0b06d187cf87edef7a7e365edd0bb91b2338b96` (base `e97e3485e274074e3a7dd338a504ae193193461f`). This handoff is a follow-up commit so the evidence payload SHA remains independently identifiable. The earlier checkpoint remains in the branch history.

## Implemented

- Added five product shield/build targets for the known `nice_nano/nrf52840/zmk` controller: 42block 42-key, Porta John 42-key, Ironhorse central/View 51-position split, and Macro15 15-key.
- Added generic product keymaps with 42, 51, and 15 bindings. The 42-key and Ironhorse maps include a thumb-held numbers/symbols/navigation layer; Ironhorse View exposes keypad digits on that layer. Macro15 remains generic. The matrix runner validates every layer's exact binding count.
- Existing personal `config/42block.*`, `config/portajohn.*`, and `config/ironhorse.*` files were unchanged in the implementation payload.

## Evidence

- `python3 product/portajohn-e97/firmware/build_matrix.py --check-only` — passed: five unique targets, 201 source bindings across all layers and 108 physical transform positions.
- `python3 -m unittest discover -s tests` — passed: one repository test.
- Official pinned ZMK firmware builds — passed 5/5. The runner built each target pristine and checked generated DTS binding arrays and selected transform counts; [RESULTS.md](RESULTS.md) records toolchain versions, UF2 SHA-256 values, mapping results, and reproduction commands. Full per-target logs and `results.json` are in `product/portajohn-e97/firmware/evidence/`.
- Simulator mapping and physical switch/controller validation — not run.

## Reproduce firmware builds

The official `zmkfirmware/zmk-build-arm` image was pinned by manifest digest `sha256:ca4978c179533772d3a77296bc628f8a3ae1ed75ee1cc8b411570f9810fd821e`. West resolves this repo's pinned ZMK revision `904c9aec8822d79149d42c8a9a77e8828eb08f5a` and its imported pinned modules.
The host denied Docker socket access; rootless Podman was available and completed the builds with the same official digest. This did not block firmware compilation.

In the container, copy the current `config/` directory to a temporary west workspace's `config/`, run `west init -l config && west update`, then run:

```sh
python3 product/portajohn-e97/firmware/build_matrix.py --workspace /path/to/west-workspace --output /path/to/build-output
```

The build runner records per-target commands and logs plus `results.json`. The full matrix is five targets; clean/pristine builds are used.

## Remaining work

1. No firmware build or mapping blocker remains. Simulator keypress replay and physical switch/controller validation are pending separate checks.
2. No mechanical conclusions are included. No speculative Dot's Mac corner, palm sculpt, joint or single-port claims are made.
