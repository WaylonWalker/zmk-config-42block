# Macro15 reference nice!nano v2: power and reset, one wire at a time

These steps describe a **proposed hand-wired assembly** using the independently native source Macro15 case, source holder, measured EEMB LP653042 3.7V 820mAh pack, and official-reference nice!nano v2 geometry. The actual controller, reset switch terminals and battery mating connector must match your hardware. The source case and simulated conductors are real native CAD; terminal and solder envelopes represent a nominal design, not certification. The diagrams use the installed coordinate system. Inspect and remove sacrificial print supports first. Do not connect a battery while soldering; disconnect USB too.

The diagram generator draws one native solid conductor at a time. Wire path lengths are measured native centerline lengths. Suggested starting cut lengths below include spare length for routing and service; actual connector and solder allowances are unmeasured. Owner confirmed BNTECHGO 30 AWG silicone flexible leads and Craftwire 24 AWG dead-soft bare round copper for matrix buses. Nominal conductor diameters are .255mm and .511mm respectively; the supplied caliper displays had an apparent zero offset and do not establish actual insulation OD. Use insulated lead wire that meets the actual controller/switch current rating and strain requirements. The CAD witnesses use assumed OD 0.7mm insulation with OD 0.8mm clearance guards; do not reduce the existing raceway from the uncalibrated measurement. Matrix bare-wire crossings need true mechanical separation/insulation; never rely on nominal CAD gap alone. The user-provided pack lead reach (including its plug) is 78.04mm. Do not cut or heat the pouch foil or factory taped terminal. Use a matching removable pigtail/breakout if the existing battery plug geometry allows; the prior conservative plug envelope doesn't fit simultaneously with the installed source sled and PCB. Actual mating plug dimensions still need confirmation.

## 1. Red: battery positive → power switch

- Native path length **51.6mm**. If making a separate pigtail to the switch, start with ~62–67mm for this branch and trim after a dry fit; this is not an instruction to cut the factory pack wire.
- Start at the verified battery positive terminal on a matching disconnected adapter. Follow the left/front outlet of the battery compartment; route alongside the new rounded reset-bypass groove and along the front raceway to the rear of the power switch.
- The holder models a three-terminal slider, but the bought switch contact arrangement is not confirmed. Measure continuity between the common and each throw; select the common and one throw so the chosen ON position closes the two terminals and OFF opens them. Insulate the unused terminal if present. Use a switch rated for the actual charger/battery current.
- Solder or attach the red conductor to one of those verified two terminals. Do not connect it to an unverified pin, RAW/USB 5V, 3V3, ground, or an unused throw. Keep solder and exposed wire clear of adjacent terminals and secure strain relief away from the pouch.

Diagram: `step-diagrams/01-battery-positive-feed.png` (source-native wire and holder, battery disconnected).

## 2. Orange: switched battery positive → board B+

- Native path **79.0mm**. Start with ~90–95mm, dry-fit and trim. Use the other of the verified two switch terminals.
- Follow the parallel return lane in the same front raceway, around the reset holder, then underneath the source nRF sled to its actual B+ pad. The two positive wires are separate insulated conductors; they are not shorted together outside the switch.
- The [official nice!nano v2 pinout](https://nicekeyboards.com/docs/nice-nano/pinout-schematic/) identifies B+ as the top battery site on the right in the manufacturer front view with USB at the top. This must be interpreted using the actual board's markings, not the underside render orientation. Do not assume a clone is identical. The reference CAD places the nominal solder cone inside the gold annulus without contacting other metal; actual bare lead length, solder fillet and board need physical verification.

Diagram: `step-diagrams/02-switch-positive-return.png`.

## 3. Black: battery negative → board B− (direct)

- Native path **50.2mm**. If making a pigtail, start with ~60–65mm including service slack; preserve the factory battery lead and verified removable connector.
- Run the black insulated conductor from the battery outlet through the existing source-integrated battery throat into the nRF bay. Route below the mounted board using the available underside clearance, then to verified B−. Do not put the switch on both positive and negative, cross the positive wires bare, or use USB VBUS/RAW by assumption.
- The official reference board's B−/GND site is the top left battery location in the manufacturer front view. Verify actual pad and connector polarity. Do not assume color alone verifies polarity; confirm with a meter.

Diagram: `step-diagrams/03-battery-negative-direct.png`.

## 4. Violet: reset switch → board RESET/RST

- Native path **32.4mm**. Start with ~41–45mm including slack and termination. Confirm actual normally-open reset contact pair with a multimeter; the physical reset switch terminal positions are not yet measured.
- Prepare the reset connection before fitting its source holder. The shown native path exits above the source holder into the new native peaked reset access ramp toward the nRF cavity, descends under the source sled and rises to the reference RESET/RST pad. In the official board front view, RESET is the fourth right-side position starting from B+ (including the extra battery row).
- The tight local terminal bend radius in the CAD witness is ~0.92mm; use actual flexible insulated wire with sufficient strain relief, and do not force this bend or strain the solder joint. The reset case relief is separate from the matrix wires and does not change key switch holes.

Diagram: `step-diagrams/04-reset-RST.png`.

## 5. Cyan: reset switch → board GND

- Native path **32.6mm**. Start with ~41–45mm. Connect the opposite normally-open reset terminal to verified GND. On the official reference board, a nearby GND is the third right-side row from B+ in the manufacturer front view. This is not a power-switch terminal or battery positive.
- Follow the second separate reset lane in the same local peaked ramp. The source guards are pairwise disjoint. Actual reset switch polarity is irrelevant only if the device is the expected unpowered normally-open contact; verify actual switch before using this wiring.

Diagram: `step-diagrams/05-reset-GND.png`.

## 6. Before battery, run checks

1. Keep battery and USB disconnected. Inspect that no insulation is nicked, exposed conductors are isolated from adjacent nets, and the switch's unused terminal cannot contact a neighboring lead. Secure the battery lead without pinching or compressing the pouch.
2. Meter the disconnected power harness: chosen power switch terminals should have continuity only in ON. Check positive path end-to-end with switch ON and open with OFF. Check negative continuity. Verify no direct short between isolated positive and negative harness conductors or to mounting screws.
3. Meter reset switch contact: normally open, low resistance only when pressed. Ensure RST wire connects only to confirmed RST and the other wire to GND. Before connecting controller, check no unintended contact to positive power wires.
4. Finish and meter every matrix/diode net as shown in the separate numbered matrix guide. Diodes are 1N4148 axial DO-35; use black cathode stripe toward the row for `col2row` firmware convention. Do not short row and column nets together.
5. Confirm correct controller reference pinout and install tested firmware over USB with the battery absent, as the [nice!nano getting-started guide](https://nicekeyboards.com/docs/nice-nano/getting-started/) recommends. Test each key and reset. Disconnect USB.
6. Verify actual battery plug polarity and voltage with a meter against the actual board B+ and B−. The EEMB pack is a rechargeable 3.7V LiPo; confirm protected pack and actual charger/current parameters from the purchased board and battery specifications. Do not bridge a charge-current jumper by default or assume clone charging behavior. Mate the battery only after all checks and with switch OFF; test switch action and normal charging according to the manufacturer's documentation. Stop if wires heat, insulation pinches, the cell swells or polarity is uncertain.

The native reference13 board variant uses the official manufacturer relative pin positions, 13 sites each side, with nominal 2.54mm pitch and estimated absolute mechanical coordinates. The earlier source proxy remains an independent retained artifact. Neither is an actual measurement of the owner's PCB. The complete matrix guide must identify a new Macro15 firmware configuration rather than claiming an existing historical 3×5 config. Sources: [official nice!nano pinout](https://nicekeyboards.com/docs/nice-nano/pinout-schematic/), [official getting started](https://nicekeyboards.com/docs/nice-nano/getting-started/), [ZMK source connector map](https://github.com/zmkfirmware/zmk/blob/main/app/module/boards/nicekeyboards/nice_nano/arduino_pro_micro_pins.dtsi), [ZMK diode direction](https://zmk.dev/docs/config/kscan), [Vishay 1N4148 DO-35 dimensional example](https://www.vishay.com/docs/81857/1n4148.pdf#page=3).

**Detachable sled follow-up:** the subsequently requested two mating machine-pin strip pairs would make the solder endpoints the verified sled-side socket tails rather than directly on the removable PCB. The steps and direct-pad coordinates above document the earlier bounded reference witness only. Follow the new sled-tail route and fit checkpoint when available; verify pin mapping with both strips mated, continuity and no shorts, and do not solder the actual clone until the connector orientation is confirmed.
