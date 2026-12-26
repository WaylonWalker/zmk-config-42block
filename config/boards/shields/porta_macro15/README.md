# Porta Macro15 USB calibration shield

## Matrix and expected keys

The five columns run left to right as viewed from above with the front edge nearest you. The shield scans rows from front to rear. ZMK's `RC(row,column)` values are zero-based. The keymap lists the rear row first, so the first binding is `RC(2,0)`.

| | C1, X −38 mm | C2, X −19 mm | C3, X 0 mm | C4, X +19 mm | C5, X +38 mm |
|---|---|---|---|---|---|
| **Column GPIO** | P0.17 (D2) | P0.20 (D3) | P0.22 (D4) | P0.24 (D5) | P1.00 (D6) |
| **R3 rear, Y +30 mm** · P1.04 (D8) | 1 | 2 | 3 | 4 | 5 |
| **R2 middle, Y +11 mm** · P0.09 (D10) | Q | W | E | R | T |
| **R1 front, Y −8 mm** · P0.10 (D16) | A | S | D | F | G |

The `col2row` scan drives columns high and reads rows with pull-downs. Wire each switch and diode in series from column to row, with the diode's banded cathode toward the row. With power disconnected, verify the GPIO positions on the actual controller, the detachable sled connector continuity, and the diode polarity.

## Calibration build

CI built `porta_macro15` for `nice_nano/nrf52840/zmk` at commit `7943b6cb7523f977fca008e6e2e74c3a9dc71219`. The firmware archive contains `porta-macro15-calibration.uf2` and expires March 26, 2027. [Macro15 firmware job](https://github.com/WaylonWalker/zmk-config-42block/actions/runs/51899193889/job/160458473703) · [Firmware archive](https://github.com/WaylonWalker/zmk-config-42block/actions/runs/51899193889/artifacts/17893430851)

For the first physical test, keep the battery disconnected and use USB only. Press each of the 15 switches individually and compare the output to the table before installing a final macro keymap. Physical controller and switch-matrix validation is pending.
