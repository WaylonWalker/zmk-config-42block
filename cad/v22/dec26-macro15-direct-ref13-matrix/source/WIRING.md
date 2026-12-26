# Macro15 direct-board wiring: historical engineering reference

A 3 × 5 diode matrix, one controller, a momentary reset, and a battery power switch. This direct-reference13 controller layout is an independent historical option; the removable machine-pin sled successor must use its own validated solder-tail geometry. Disconnect the battery while building. The photos/diagrams here must match the current native revision before using them as a cutting or assembly guide.

## Before soldering

- Identify the actual controller and its printed pad labels. The proposed mapping below is for the nice!nano-compatible pin layout, not a confirmed clone.
- Check the switch terminals with a continuity meter. Use its common contact and the contact closed when the switch is ON. Do not guess based on pin order.
- Check the battery connector polarity with a meter; red normally means positive, but do not trust a JST housing or wire color alone. Use a single-cell battery compatible with the actual controller's charging circuit.
- Use 15 owner-confirmed axial 1N4148 DO-35 diodes. In the proposed `col2row` matrix, each diode's stripe (cathode) goes to the row. The unstriped end connects to the corresponding switch terminal. The other switch terminal joins its column. The electrical diode direction must match the firmware.
- USB-only firmware and matrix testing first. Install the battery last.

## 1–3. Row conductors

Rows are numbered from the key field's front/palm edge toward the rear in the CAD coordinate system, not from the viewer's left/right. Each row connects five diode cathodes. Do not bridge to another row.

| Step | Native row Y | Proposed nRF GPIO | nice!nano pad |
|---|---:|---|---|
| 1. Row 1 | −8 mm | P0.10 | D16 |
| 2. Row 2 | 11 mm | P0.09 | D10 |
| 3. Row 3 | 30 mm | P1.04 | D8 |

The source-reference continuous conductor guards and controller terminal proxy have passed actual native body, cover, door, screws, measured pack, holder, reference PCB and power guards. See the split material centerline measurements below; actual diode anode/terminal installation is still open.

## 4–8. Column conductors

Each column connects one terminal of the three switches at that column. Keep column conductors isolated from all rows except through the switch + diode. Number from the CAD X datum (check underside orientation before soldering).

| Step | Native column X | Proposed nRF GPIO | nice!nano pad |
|---|---:|---|---|
| 4. Column 1 | −38 mm | P0.17 | D2 |
| 5. Column 2 | −19 mm | P0.20 | D3 |
| 6. Column 3 | 0 mm | P0.22 | D4 |
| 7. Column 4 | 19 mm | P0.24 | D5 |
| 8. Column 5 | 38 mm | P1.00 | D6 |

Actual source-reference column guards reach each proposed board pad. See separate 24 GA rigid copper and 30 AWG flexible jumper measurements below. Do not cut wire to key-grid distances or assume the new removable sled uses these lengths.

## Wire materials and source-reference centerline lengths

- Owner-confirmed Craftwire USA 24 GA round 99.9% pure dead-soft bare copper, nominal Ø0.511 mm: matrix traces. Bare wires must remain physically separated at every crossing. Use continuity tests; no assumption of insulation.
- Owner-confirmed BNTECHGO 30 AWG flexible silicone wire, nominal conductor Ø0.255 mm: jumpers, reset and power. Finished insulation OD is not verified; CAD candidate Ø0.7 and conservative mechanical guard Ø0.8.
- 1N4148 axial glass diodes, owner-confirmed. Reference DO-35 body 1.50–1.75 mm OD, max 3.4 mm length, lead Ø0.55 mm max; maker/actual sample measurements still needed. The diode stripe is the cathode and goes toward the row.

| Net | Bare 24 GA CAD path | Flexible 30 AWG CAD path |
|---|---:|---:|
| Row-1 → D16 | 102.1 mm | 94.6 mm |
| Row-2 → D10 | 102.2 mm | 110.5 mm |
| Row-3 → D8 | 102.2 mm | 112.2 mm |
| Column-1 → D2 | 62.3 mm | 58.6 mm |
| Column-2 → D3 | 62.5 mm | 73.5 mm |
| Column-3 → D4 | 62.6 mm | 88.7 mm |
| Column-4 → D5 | 62.7 mm | 104.2 mm |
| Column-5 → D6 | 62.7 mm | 120.0 mm |

These are centerline lengths from the actual native route, not cut lengths. Flexible leads need physically measured strip/trim allowance (controller removable option not included). Do not add the diode body or its own lead lengths to the bare row bus. Splice clearance uses a separate .9 mm mechanical guard.

## 9. Reset

Connect a normally-open momentary reset between the actual controller's RST and GND pads. Confirm switch operation with a meter before connecting. Individual reset wire paths and lengths remain pending; leave enough physical service slack to lift the controller without stressing pads.

## 10–12. Power conductors

The current CAD witness uses assumed 0.7 mm insulated wire and 0.8 mm mechanical guard OD. The three lengths below are native swept centerline lengths, not physically measured wire and not cut lengths. Add the service loop and terminal/connector allowances measured on the actual parts; a universal allowance is not yet validated. Do not solder the cell's foil tabs.

| Step | Path | CAD witness |
|---|---|---:|
| 10 | Battery positive to switch common | 51.60 mm |
| 11 | Switch output to controller B+ | 77.57 mm |
| 12 | Battery negative directly to controller B− | 48.73 mm |

The separate real native wire diagrams generated from the case section and three swept wire solids are intentionally marked engineering witnesses. The actual controller solder pad and switch pin identity must be established before wiring; the nRF positive is representative. A battery connector/charging arrangement is not electrically certified.

## 13. Continuity and power-up

1. With USB and battery disconnected, ring out each row and column independently. They must not short to neighboring nets. Confirm the diode stripe orientation at every key.
2. In diode-test mode, press one switch at a time and verify the corresponding column-to-row diode path, not adjacent matrix paths.
3. Check the power switch OFF/ON continuity and verify that B+ and B− are not shorted. Confirm battery plug polarity.
4. Flash and test all 15 positions using USB alone with the battery disconnected. The mapping here is a proposed Macro15 overlay, not a verified existing firmware build.
5. Install the battery only after passing these checks and the actual connector/charging configuration is confirmed. Check that the closed cover does not pinch or stress any wire.

## Primary documentation

- [Nice Keyboards: nice!nano getting started](https://nicekeyboards.com/docs/nice-nano/getting-started/) — battery pads and reset.
- [Vishay 1N4148 DO-35 package drawing](https://www.vishay.com/docs/81857/1n4148.pdf#page=3) — reference diode dimensions.
- [ZMK matrix scanner configuration](https://zmk.dev/docs/config/kscan) — diode direction and GPIO configuration.
- [ZMK nice!nano connector source](https://raw.githubusercontent.com/zmkfirmware/zmk/main/app/module/boards/nicekeyboards/nice_nano/arduino_pro_micro_pins.dtsi) — proposed GPIO-to-pad labels.
