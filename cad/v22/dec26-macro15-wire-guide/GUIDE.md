# Macro15 wire-by-wire (stationary matrix margin V2)

**Engineering build guide, not production release.** Actual native eight-net
matrix guard, all 68 matrix/power pair groups, fixed hardware, complete
withdrawal, and intended stationary tail metal proxy checks passed. Physical
wire retention, diode/socket solder installation, actual board/strip and
charging fit still need testing.

## Stop before power

Unplug USB and disconnect the battery. The genuine nice!nano manufacturer's
[getting started instructions](https://nicekeyboards.com/docs/nice-nano/getting-started/)
explicitly prohibit sockets or post headers on B+ / B−. The current model's
stationary battery-tail paths are verified mechanically only. **Do not wire
B± via the modeled headers on a genuine nice!nano.** Identify the actual
controller, verify its approved battery/charging arrangement and polarity, and
choose a supported dedicated polarized connector before connecting battery
power. Clones are not presumed equivalent. The board must be removable
without pulling or shorting its battery leads; that electrical design is
unresolved. Never solder a live battery or cell foil tabs.

Use the CAD coordinate plan, USB/palm edge at bottom. It is not a mirrored
underside photograph. Confirm the actual printed controller pin labels,
strip orientation, and connector continuity before soldering. Pre-wire the
stationary female strip outside the case; male strips move with the board.
Do not let solder wick into the separable contacts or force the board.

## Materials and one-key diode test

- 24 AWG Craftwire dead-soft bare copper; nominal .511 mm.
- 30 AWG BNTECHGO flexible silicone jumper; nominal .255 mm core, CAD jacket
  .7 mm and guard .8 mm (actual finished OD unknown).
- 15 owner-confirmed axial 1N4148 diodes. For **COL2ROW** firmware: column →
  switch → unbanded diode anode → banded cathode → row. The branch access
  lines are diode locations, not direct copper row-to-switch shorts.
- Insulate splices and exposed crossings as needed. Use measured strip/trim
  allowance; the .9 mm splice guard is a modeled mechanical limit, not a
  solder joint certificate. Avoid loose loops in the PCB withdrawal bay.
- The original V9a switch negative is user-proven and remains frozen;
  nominal diode/fork placement still has an unresolved native material
  interference. Fit one actual switch/socket/diode physically first. Do not
  carve the source pocket to force an inferred model to fit.

## Wire sequence

The PDF gives one highlighted actual native conductor per page, with the
exact end pin and splice. Lengths are finished centerline estimates, not
pre-cut lengths. Cut extra only to trim/solder on the actual part; no
unverified dangling slack in the service bay.

| Step | Net | GPIO / pin | Bare 24 AWG | Flexible 30 AWG |
|---|---|---|---:|---:|
| 1 | R1 front | P0.10 / D16 | 102.10 mm | 106.88 mm |
| 2 | R2 middle | P0.09 / D10 | 102.15 mm | 123.38 mm |
| 3 | R3 rear | P1.04 / D8 | 102.19 mm | 124.74 mm |
| 4 | C1 left | P0.17 / D2 | 62.26 mm | 68.15 mm |
| 5 | C2 | P0.20 / D3 | 62.46 mm | 83.22 mm |
| 6 | C3 | P0.22 / D4 | 62.59 mm | 99.05 mm |
| 7 | C4 | P0.24 / D5 | 62.68 mm | 115.56 mm |
| 8 | C5 right | P1.00 / D6 | 62.74 mm | 131.28 mm |
| 9 | Battery negative candidate | B− | — | 69.85 mm |
| 10 | Battery feed candidate | ON switch pair A | — | 51.79 mm |
| 11 | Switched positive candidate | ON switch pair B → B+ | — | 83.83 mm |
| 12 | Momentary reset | RST | — | 41.25 mm |
| 13 | Momentary reset | GND | — | 41.43 mm |

Steps 9–11 remain battery electrical-release blocked; use drawings to
review the native mechanical routing only. For the switch, identify the
pair closed in ON and open in OFF with a meter. The CAD endpoints do not
prove common/throw identity. The third terminal is unused and insulated.
RST-to-GND must close only when the normally-open switch is pressed.

## Check before power

1. With controller, USB and battery disconnected, ring each row and
   column independently. With all keys open no cross-net continuity.
2. Diode-test mode: red probe on column, black probe on row, one switch
   pressed; forward diode reading only, reversed probes should block.
   Check every one of the fifteen key positions.
3. Meter reset normally-open and the power switch ON/OFF. Check no direct
   short in the isolated battery leads. Verify actual polarity before any
   connection; a red wire or keyed connector alone is not proof.
4. Use the exact compiled calibration shield with USB alone, only on
   confirmed compatible hardware. Tested source: 7943b6c,
   porta_macro15 / nice_nano/nrf52840/zmk. [Firmware job](https://github.com/WaylonWalker/zmk-config-42block/actions/runs/51899193889/job/160458473703),
   [artifact (expires March 26, 2027)](https://github.com/WaylonWalker/zmk-config-42block/actions/runs/51899193889/artifacts/17893430851).

       R3 rear    1 2 3 4 5
       R2 middle  Q W E R T
       R1 front   A S D F G

5. Before physical service unplug USB, disconnect battery, remove cover,
   confirm female-side wires remain restrained and PCB slides without
   scraping the wires. Confirm the assembled cover pinches nothing.
6. Battery connection remains blocked until the real board, approved
   connector and compatible battery/charging arrangement are established.

Primary references: [nice!nano pinout and schematic](https://nicekeyboards.com/docs/nice-nano/pinout-schematic/), [nice!nano getting started](https://nicekeyboards.com/docs/nice-nano/getting-started/), [ZMK matrix scanner](https://zmk.dev/docs/config/kscan), [Vishay 1N4148 reference DO-35 data](https://www.vishay.com/docs/81857/1n4148.pdf#page=3).
