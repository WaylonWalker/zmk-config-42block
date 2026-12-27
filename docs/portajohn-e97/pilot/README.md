# Porta John 42 pilot parts and bench plan

This one-unit plan follows the exact `e97e3485` case proof, the five-target product firmware build, and the resolved A1 replay. Dot’s canonical `a242a0c` is a separate source. Use [parts.csv](parts.csv) for quantities, per-line purchase allowances and stage labels. The finished keyboard is on hold for native harness, mounting and physical checks.

## Purchase and cost

| Stage | USD parts allowance | Basis |
| --- | ---: | --- |
| USB-first full pilot | $93.34–189.55 | One pilot with purchase packs, spares and conditional case/harness hardware |
| Battery stage increment | $14.00–36.00 | One identified protected pack, complementary connector, disconnect and insulation |
| Combined allowance | $107.34–225.55 | Before tax, delivery, labor, failed prints and tooling |

The five already-sliced parts account for 347.80 g at $20/kg ($6.96). The caps, two service plates, separate door, carrier, keepers and controller mount have separate provisional filament allowances. The build uses exactly 42 switches, 42 sockets, 42 axial diodes and 42 caps (36 standard and six saddle). The order plan has 45 switches, 50 sockets, 50 diodes and three spare caps. [A1 slicing evidence](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-manufacturing-a1/docs/portajohn-e97/manufacturing)

Price references checked December 27, 2026. The low switch allowance uses Akko’s listed starting price for V3 Creamy Yellow Pro, and the diode line uses the DigiKey 50-piece extended price for `1N4148-TAP`. The controller line uses Typeractive’s $25 reference listing, which showed sold out. DUROCK 50-pack is a sample family with an estimated $6–12 allowance. Generic amounts in the CSV are budgeting ranges rather than quotes. [Akko switches](https://en.akkogear.com/product/akko-v3-cream-yellow-pro-switch-45pcs/) · [Vishay diodes](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/1N4148-TAP/3104053) · [nice!nano listing](https://typeractive.xyz/products/nice-nano) · [DUROCK 50-pack](https://upgradekeyboards.com/products/durock-hotswap-sockets)

## Matrix harness, provisional pending physical ownership

| Interface | Housing | Horizontal SMT header | Populated contacts |
| --- | --- | --- | ---: |
| Left | JST `GHR-12V-S`, 16.25 mm wide | `SM12B-GHS-TB`, 18.25 mm wide | 10 |
| Right | JST `GHR-14V-S`, 18.75 mm wide | `SM14B-GHS-TB`, 20.75 mm wide | 10 or 13 |

Use `SSHL-002T-P0.2` terminals and round insulated 26–30 AWG wire with actual 0.76–1.00 mm jacket OD. Plan 30 terminals for up to 23 populated positions plus seven practice/spare contacts. Reserve two mating samples of each housing/header, two passive boards, two carriers and two keepers. The two early interior locations failed. The latest underside carriers place their connector centers at `(±35.5, 25) mm` and their portals at `(±24, 25) mm`. The two carriers and keepers are valid single solids with a 1.0 mm minimum designed ligament. The installed battery guards clear the carrier and bounded jacket paths in native CAD. Confirm the actual housing, contact, tail and latch, positive mounting, wire slack, full battery/cover assembly, desk and driver access on samples. Carry `R0–R3, C0–C5` on pins 1–10 at each seam. Leave left pins 11–12 and right pin 14 open. Populate right pins 11–13 with `C6–C8` only if continuity and the actual center switch/socket/diode ownership require them. Print pin-one witness labels using the actual mating views. [JST GH dimensions and mating family](https://www.jst-mfg.com/product/index.php?lang=2&series=105) · [Current native CAD handoff](https://github.com/WaylonWalker/zmk-config-42block/blob/8426ab8e88f9852efbe124b22e3fb32bf371ab1a/cad/v22/coord-e97-harness-service/HANDOFF.md)

| Wire group | Provisional planning stock |
| --- | ---: |
| Local 24 AWG bare matrix buses | 1,860 mm planned over eight row and twelve column pieces. Buy 3 m. The script derives each cut allowance from CAD key-center chords with 20% allowance and 12 mm handling trim. |
| Left GH pigtails | 10 × 180 mm stock allowance |
| Right GH pigtails | 13 × 250 mm maximum-population stock allowance |
| Center shared rows | 240, 205, 175 and 245 mm allowances for one source-style long-U route scenario |
| Center left-column pass-through | 6 × 125 mm stock allowance |
| Signal-wire total | 6,665 mm provisional with up to 23 crimped pigtails. Buy 10 m of compliant stranded wire for fit trials, service slack and rework. |

The four historical center row axes total about 696.12 mm before service/termination allowance. The current CAD gives a 15.6874 mm inboard stub per net (23 total, 360.8102 mm of modeled stub centerline) to the Z=5 mm portal with a 3 mm bend radius and 0.25 mm adjacent jacket clearance. It leaves actual terminal reach and installed slack unmeasured. Treat the stub as a partial route within the purchase allowance above. Measure each relaxed path and both actual anchors with a sacrificial lead before cutting. Record the straight and maximum withdrawal lengths, local bend radius, slack remaining at full disconnect, conductor color, and positive solder/PCB termination. Treat the 15–25 mm extra pigtail allowance as a starting fit trial and check it against real plug travel and controlled cable routing. [Historical route and pin proposal](https://github.com/WaylonWalker/zmk-config-42block/blob/bf9752d5bef156a7949d22b23ef2f683c586fcc8/cad/v22/dec26-porta42-detachable-harness-plan/README.md)

## Mechanical hardware and owner measurements

- **Seams.** Budget four M4×0.7×8 socket-head screws, two per seam, as planning stations. Match both original printed coupon halves and the actual successful insert lot first. The measured longer reference insert is Ø6.01 × 6.00 mm, and earlier coupon or short receiver definitions use different inserts. Preserve the successful hardware and register samples. [Measured insert reference](../../../cad/v22/dec26-measured-m4-insert/README.md) · [Earlier two-station coupon](../../../cad/v22/dec25-swarm/m4-direct-registration/REGISTERED-README.md)
- **Bottom and door.** The paired service-plate reference has five M4×8 stations. The flush door adds one. Separate the plate/door short receiver stack from the printed seam insert. Check head diameter and height, recess depth, actual thread engagement, blind-end clearance and driver access. The practical reference screw has a Ø7 mm × 4 mm head and 3 mm drive. The Fastenal example standard permits a 7.22 mm head, so confirm the sample rather than treating nominal CAD as a purchase tolerance. [Plate proof](../../../cad/v22/dec26-broad-plate-standard-recess/README.md) · [Door proof](../../../cad/v22/dec26-center-door-standard-recess/README.md) · [Fastenal ISO 4762 dimensions](https://www.fastenal.com/content/product_specifications/M.SHCS.4762.8.8.BO.03.pdf)
- **Carrier.** The underside candidate uses four Ø2.2 mm keeper holes total at `x=±29.4625 mm`, `y=11.2/38.8 mm`. Its provisional keeper-tool shaft and barrel clear in CAD. The separate front M4 approach still intersects the original side and center stock, so record the accessible axis and actual tool/head envelope on the printed interface. Verify a retained joint with the real PCB, latch and grip/tool clearance before selecting M2 screw length, washers or nut capture. Mounting the carrier to the case needs a proven restraint. Measure the actual lowest occupied point, cover aperture and feet before buying four nominal feet. Record screw stack and head/tip clearance at each location.
- **Switches.** Bring three samples of the intended switch/socket and diode lot and an existing printed V9a witness. Measure the socket body and terminal envelope, switch pin and cap-stem engagement, and diode body, then identify which part retains each socket at the crossover sites on both seams. Use the exact proven family after that comparison.
- **Controller and controls.** Measure the real nRF52840 board and plugs, including USB overhang, installed socket height and extraction direction. The genuine nice!nano v2 is a candidate. The Pro Micro form-factor reference is about 18 × 33 mm with 2.54 mm pitch and a 3.2 mm board/USB thickness. Measure the provisional 6 × 6 mm reset switch body, stem height and lead exits, plus the slide switch body and travel, before selecting parts. [nice!nano reference and installation](https://nicekeyboards.com/docs/nice-nano/getting-started/)
- **Battery.** The recorded LP653042 sample measures 43.50 × 29.92 × 6.46 mm including tape and 78.04 mm lead reach. EEMB’s published same-family variants have different packaged dimensions and termination, so confirm the exact protected leaded pack, maximum envelope, polarity, protection, mating connector and charger compatibility. Measure clearance with the housing and clamp through assembly and door travel. Keep the pack out of the USB-first build until those checks pass. [Owner measurements](../../../cad/v22/dec26-measured-eemb/README.md) · [EEMB protected-pack listing](https://eemb.store/products/lp653042)

## Pilot assembly and inspection

Record `PASS`, `FAIL`, `HOLD` or `NOT DONE`, actual readings and photos at every gate. Time ranges are hands-on planning estimates for one unit, excluding printing, curing and rework.

| Gate | Minutes | Record |
| --- | ---: | --- |
| 1. Inspect print and dry geometry | 35–60 | Part IDs and hashes, supported spans, warning regions, warpage, 42 seats, seam rocking/step/gap, cover clearance. Check accepted V9a witness before processing all seats. |
| 2. Fit case hardware | 20–40 | Station-by-station screw stack, measured insert, pilot and head seating, tip bottom-out, actual driver envelope, cover/door access. Complete after drawing and coupon agreement. |
| 3. Install sockets and matrix | 65–110 | Inspect 42 socket seats, 42 diode bands toward rows, solder joints, channel cover/insulation and all eight crossover sites. Record RC map and controller pinouts. |
| 4. Build and fit detachable harness | 45–90 | Match each pin end-to-end, check crimp retention and keyed mating, record cut lengths and relaxed service slack. Cycle release and full withdrawal unpowered and inspect clamp/board movement, feet and driver clearance. |
| 5. Validate USB-first | 30–50 | Keep battery disconnected. Check 16 unique nets for opens/shorts and all 42 diode paths before powering. Flash the verified generic Porta John build and record all 42 positions, layer access and selected multi-key combinations. |
| 6. Fit covers and check service | 20–35 | Repeat full reseat/access/withdrawal with the lid, plug and real tools. Check cable pinch, guides, seam datum and contamination after servicing. |
| Optional battery stage | 20–35 | Once approved, follow the actual board and protected-pack manufacturer guidance and log charged operation, switched-off behavior and door/service clearance. |

**USB pilot labor:** 215–385 min. **With released battery stage:** 235–420 min. Record actual time against the retained estimates. [Handwiring and GPIO map](../../../HANDWIRING_GUIDE.md) · [Five-target firmware evidence](https://github.com/WaylonWalker/zmk-config-42block/blob/coord/portajohn-e97-firmware/docs/portajohn-e97/firmware/RESULTS.md) · [Physical inspection record](https://github.com/WaylonWalker/zmk-config-42block/blob/coord/portajohn-e97-manufacturing-a1/docs/portajohn-e97/manufacturing/inspection-checklist.md)

Run `python docs/portajohn-e97/pilot/check_pilot.py` from the repository to verify the source layout, quantities/stock assumptions and cost arithmetic.
