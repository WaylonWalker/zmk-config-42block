# Porta John E97 product firmware matrix

This directory documents isolated generic product keymaps and reproducible ZMK builds for the physically wired layouts present at base `e97e3485e274074e3a7dd338a504ae193193461f`.

## Targets

`product/portajohn-e97/firmware/matrix.json` is the build manifest. It contains five `nice_nano/nrf52840/zmk` targets: the 42block and same-matrix Porta John monoblocks, the 51-position Ironhorse split (42 central plus nine View positions), and Macro15. CAD-only layout candidates and undocumented controller pinouts are excluded.

The product keymaps live under `config/product/portajohn-e97/`. The 42-key map and Ironhorse's 51-position map each have a reachable `Numbers, Symbols, Nav` hold layer on the third left thumb; Ironhorse's nine View positions provide keypad digits while that layer is held. Macro15 remains a plain generic 15-key map. New product shields include the existing physical overlays, while preserving established shield names and build entrypoints. Existing personal keymap/config files are not edited.

## Reproduce

Use the official `zmkfirmware/zmk-build-arm` container and initialize west from `config/west.yml`. The manifest pins ZMK at `904c9aec8822d79149d42c8a9a77e8828eb08f5a` and imports its pinned Zephyr/modules. Then run:

```sh
python3 product/portajohn-e97/firmware/build_matrix.py --check-only
python3 product/portajohn-e97/firmware/build_matrix.py --workspace /path/to/west-workspace --output /path/to/build-output
```

The runner validates every layer's exact binding count, physical transform counts, product shield files and matrix references before starting builds. It uses clean per-target build directories, records each full build log, checks generated DTS layer and transform counts, and writes `results.json`. Any target may be selected with repeatable `--target <matrix-id>` arguments.

## Evidence state

Build compilation, simulator evidence, and physical validation are separate claims. Build results and toolchain identity are recorded in `RESULTS.md` after the matrix run. No simulator input-report test or physical switch/controller test is implied by a successful compile. Physical validation remains pending.
