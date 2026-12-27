# Porta John E97 firmware build results

## Build evidence

The full product matrix compiled **5/5** targets for `nice_nano/nrf52840/zmk`. Each build used a pristine target directory. Per-target build logs and the machine-readable summary are checked in at [firmware evidence](../../../product/portajohn-e97/firmware/evidence/).

| Target | Product shield | Generated bindings | Generated matrix positions | UF2 SHA-256 |
| --- | --- | ---: | ---: | --- |
| 42block-42-key | `pj_product_42block` | 42 / 42 | 42 | `5402f71c4098083de5fb44e1c889fd20b446cc1bd79c63f81dce1a4f9960114e` |
| portajohn-42-key | `pj_product_portajohn` | 42 / 42 | 42 | `e1f0139fe592c611cadb3684b86e19801ccdcd68897754007a2b1e1980202bb6` |
| ironhorse-central-42-key | `pj_product_ironhorse` | 51 / 51 | 51 | `373de229e9e503234419127a84ffb29e29de769f2b88adb9b5603b8e877db136` |
| ironhorse-view-9-key | `pj_product_ironhorse_view` | 51 / 51 | 51 | `0a266542428d2156107b5ca504b37bea130f27d3874c1c31bb5e0f79d9ce6715` |
| macro15-15-key | `pj_product_macro15` | 15 | 15 | `f15346b28438e618a1afb658607d230bd53ce6ab9f2dea1685b2d27174e5e8a1` |

The binding column lists `base / numbers-symbols-navigation` layer counts. Generated `zephyr.dts` checks passed for every target: every layer's binding count matches the source keymap and the selected matrix transform has the expected count. The Ironhorse pair each compiles the complete 51-position shared transform/keymap: 42 central positions plus nine View positions. This is build-time mapping evidence, not a simulated keypress test.

## Toolchain

- Official image: `docker.io/zmkfirmware/zmk-build-arm@sha256:ca4978c179533772d3a77296bc628f8a3ae1ed75ee1cc8b411570f9810fd821e`
- ZMK manifest revision: `904c9aec8822d79149d42c8a9a77e8828eb08f5a`
- Zephyr: `v4.1.0+zmk-fixes`
- Zephyr SDK: `0.16.9`
- west: `1.5.0`
- DTC: `1.6.0`

The official image was used through rootless Podman because this host denied Docker socket access. No global toolchain setup was changed.

## Reproduction commands

Run from the repository root. `SRC` is this checkout; the west and output directories are disposable local paths.

```sh
SRC="$PWD"
WEST_DIR=/tmp/portajohn-e97-west
OUT_DIR=/tmp/portajohn-e97-output
IMAGE=docker.io/zmkfirmware/zmk-build-arm@sha256:ca4978c179533772d3a77296bc628f8a3ae1ed75ee1cc8b411570f9810fd821e

mkdir -p "$WEST_DIR" "$OUT_DIR"
podman run --rm -v "$SRC:/src:ro,Z" -v "$WEST_DIR:/workspace:Z" -w /workspace "$IMAGE" \
  sh -lc 'cp -a /src/config /workspace/config && west init -l config && west update'
podman run --rm -v "$SRC:/src:ro,Z" -v "$WEST_DIR:/workspace:Z" -v "$OUT_DIR:/out:Z" -w /workspace "$IMAGE" \
  python3 /src/product/portajohn-e97/firmware/build_matrix.py --workspace /workspace --output /out
```

The runner prints each exact west build invocation, saves a log per target and verifies every generated DTS layer count and matrix mapping before returning success. For a mapping-only check over completed builds:

```sh
python3 product/portajohn-e97/firmware/build_matrix.py --verify-only --output /tmp/portajohn-e97-output
```

## Separate validation states

- **Build:** five firmware builds passed and each generated DTS has the expected map/key counts.
- **Simulator:** no host input simulator or recorded keypress replay was run.
- **Physical:** no controller, diode, switch, split-link or key-output check was run. Physical validation remains pending.

Existing personal keymaps/configs are byte-for-byte unchanged from the task base. No shared-file coordination is required; all implementation files are new product shield, product keymap, matrix runner, and firmware evidence paths.
