# Porta John

A family of handwired, 3D-printed ergonomic keyboards with MX hot-swap seats and a 19 mm key pitch. Choose a three-piece monoblock or two independent halves. The thumb positions stay relative to the finger keys between layouts.

**Engineering previews, not released print kits.** The native CAD is being rebuilt from editable source. CI generates actual CAD and proof renders. Each preview is labeled with its source commit and verified geometry scope.

[![Native Porta John CAD gallery](https://raw.githubusercontent.com/WaylonWalker/zmk-config-42block/cad-gallery/gallery.png)](https://github.com/WaylonWalker/zmk-config-42block/tree/cad-gallery)

[Gallery and STEP/STL downloads](https://github.com/WaylonWalker/zmk-config-42block/tree/cad-gallery) · [Native CAD CI runs](https://github.com/WaylonWalker/zmk-config-42block/actions/workflows/native-cad-proof.yml) · [Native CAD source](cad/v22/native-proof-ci/README.md)

## Choose a layout

| Monoblock | Width | Layout |
| --- | ---: | --- |
| 42 | 360 mm | Original, 6 × 3 + 3 thumbs per hand |
| 36 wide | 360 mm | 5 × 3 + 3 thumbs, hands moved outward |
| 36 narrow | 322 mm | 5 × 3 + 3 thumbs, reduced stock |
| 36 compact | 289 mm | Candidate: hands moved inward; hardware clearances checked separately |
| 54 | 360 mm | 6 × 4 + 3 thumbs per hand |

Standalone splits come in 36, 42 and 54 keys. They share the same thumb geometry, have no built-in hand angle, and use slim individual cases. Choose spacing and angle at your desk.

### Macropads

- **3 × 5 (15 keys):** full-height MX, native switch pockets, concealed M4 fasteners and a battery/controller compartment. Latest wiring and removable-support proofs are in development; CI gallery and downloads will follow the combined source verification.
- **3 × 3 (9 keys):** new compact 92 × 84 mm footprint with actual nine native switch cuts. [USB-only layout](cad/v22/dec26-macro9-near-square-layout/README.md) (18 mm body) and [wireless modular](cad/v22/dec26-macro9-compact-wireless-modular/README.md) (29 mm body, separate insulated battery compartment). Final fastening, removable controller and wiring are in progress. The older [tapered prototype](cad/v22/dec26-macro9-tapered/README.md) is retained as historical design evidence.

Optional smooth silhouette-matching wedge stands are in development for the macropads; fit-tested initial cradles are an engineering baseline.

The main gallery shows only fully populated native CAD; representative engineering previews are listed separately. Even full-population CAD needs final fastening, wiring and physical fit tests.

A wire-by-wire assembly guide is in development: rows, columns, controller pins, reset, battery and power switch, with native routed-wire diagrams and continuity checks.

The [Macro15 calibration firmware](config/boards/shields/porta_macro15/README.md) is an isolated 15-key matrix test for the documented controller pin map. Its CI build and physical test are pending. The [two-key wiring fit coupon](cad/v22/dec26-macro15-two-key-diode-coupon/README.md) tests the native switch seat, 1N4148 diode and copper trace geometry; the exact solder pose needs physical confirmation.

The new removable controller sled is being designed around two round-pin male header strips on the controller and two matching female socket strips on the sled. The wiring stays with the keyboard when the controller is removed.

## Build and firmware

- [Native CAD source and reproducible proof](cad/v22/native-proof-ci/README.md)
- [Print and evaluate the physical fit coupons](cad/v22/dec26-physical-calibration-kit/PRINT-AND-TEST.md)
- [Gallery and download policy](docs/cad-gallery.md)
- [CAD overview](cad/README.md)
- [Porta John keymap layout](config/portajohn.json)
- [Handwiring and firmware notes](HANDWIRING_GUIDE.md)

## 42block firmware

This is my zmk config for my handwired 42 key monoblock travel board designed to rest on top of a laptop comfortably without pressing any keys 
underneath it.  It prints in two solid chunks that are glued together.  Its thick enough that keys will not protrude up so that it can be flipped over and stuffed in a bag facing the laptop.

![42block](https://github.com/user-attachments/assets/e42129ac-5e9f-4919-964a-d230ac8909a2)

### Build artifacts

- `42block` — 42-key monoblock keyboard.
- `portajohn` — existing Portajohn build.
- `ironhorse-central` — Ironhorse central build. It pairs with host devices
  and receives View's split input.
- `ironhorse-view-peripheral` — nine-key Ironhorse View BLE split peripheral
  with a local SSD1306 display. It is not a host-pairable keyboard.
- `ironhorse-central-reset` / `ironhorse-view-peripheral-reset` — validated
  settings-reset images for clearing both halves before re-pairing.

Porta John has a separate [CAD-derived layout](config/portajohn.json) for keymap visualization; it shares the 42block firmware matrix.

The consolidated Porta John CAD sources, strict build commands, reference STEP files, and current geometry status are in [cad/README.md](cad/README.md). CAD checks run in a separate workflow from the ZMK firmware build.

See [HANDWIRING_GUIDE.md](HANDWIRING_GUIDE.md) for View wiring, split pairing,
and Android Key Mapper limitations.
