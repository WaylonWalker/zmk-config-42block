# TickleMyKeys macropad interchangeable bases

**Physical review guide — not a production release.** The same Macro15 or Compact Macro9 body, existing bottom-cover interface, 2 mm source panel and M4×8 socket-head cap screws are used for all four base choices. The native angled base replaces the flat broad bottom cover; it is not a stand that clips onto the flat cover. Neither the independent battery door nor the hidden body-joining screws becomes an extra stand fastener.

![Interchangeable base profiles and screw access](accessory-schematic.svg)

## Choose a base

| Base | Use | Front / rear rise, Macro15 | Front / rear rise, Macro9 |
|---|---|---:|---:|
| Flat | Lowest profile, easy battery access | 2 mm flat panel | 2 mm flat panel |
| 15° | Everyday, including wired use if plug fits | 4.50 / 42.81 mm | 4.50 / 26.24 mm |
| 30° low | Sleek wireless use; short/right-angle USB plug only after checking | 4.50 / 78.50 mm | 4.50 / 46.50 mm |
| 30° raised | More room for a straight USB plug, same silhouette | 10.50 / 84.50 mm | 10.50 / 52.50 mm |

Rise is the nominal base height at the original front/rear cover outline, not total assembled keyboard/keycap height. The body footprints are 116 × 148 mm (Macro15) and 92 × 84 mm (Compact Macro9). Increased tilt changes the desk projection; it does not change the original body. Angle choices do not imply actual purchased cable fit.

## Print

1. Choose the native STEP/STL for **your body and selected base**, from the matching source-built physical review artifact. Do not mix Macro15 and Macro9, or the rejected 45° study.
2. For angled bases, place the broad horizontal desk-contact face on the bed. The generated tilt STL is already desk-down; do not rotate the sloped case mating face to the bed. Inspect the flat cover's own print-oriented artifact rather than the installed assembly STEP.
3. A reasonable first prototype on the Bambu A1 is 0.20 mm layers, 3–4 walls, 10–15% infill and your normal material profile. These are trial settings, not proven strength or slicer results. Inspect the deep screw/driver tunnels and bridge sections in the actual slicer. Avoid support that cannot be removed from a deep tunnel. Print a small hardware fit coupon first if your inserts or filament differ.
4. Real raw mesh checks and desk-down geometric screens passed for the 15° and both 30° candidate designs. They are not a support-free physical print guarantee. After printing, verify the underside sits flat, no lip is distorted, screws reach their original flat bearing seats, and the base fits without forcing. Use a thin continuous non-slip pad or sheet if needed, not individual protruding feet.

## Swap the base

1. Turn the macropad off, unplug USB, and set it face-down on a soft, clean surface. Support the case without loading the keycaps. If accessing electronics, follow the battery disconnect instructions below first.
2. Remove **only the broad bottom-cover screws**, not the separate battery-door screws or the hidden body-to-body fasteners. Use the same nominal M4×8 socket-head screws for the replacement. The original boss, insert and thread engagement remain unchanged. Check your actual hex driver (nominal 3 mm for standard M4 SHCS); use a straight, sufficiently long driver shaft through the recessed tunnel.
3. Lift the old base away along the case-normal direction. Keep the independent battery door installed. Do not pull on wires or pry against the pouch.
4. Place the new base against the original mating face and align the original screw positions. Start all screws by hand, then snug evenly. Do not use longer screws to compensate for the wedge height, overtighten heat-set inserts or force a mismatched seat. Check actual insert dimensions against the source nominal Ø6.3 × 4 mm before heating or installing. The accessory holds the original body, not a new support frame.

**Driver access by model**

- **Macro15:** four broad-cover M4×8 screws. Flat: all from underneath. All 15°/30° options: two front screw paths exit the desk underside, and two rear screw paths exit the discreet rear access ports. The original screw heads stay recessed; the rear holes are deliberately tool access, not exterior screw heads.
- **Compact Macro9:** three broad-cover M4×8 screws. Flat and all 15°/30° candidates: all three tool paths exit underneath. Four separate module-joining M4 screws are concealed under the broad plate; leave these alone during routine base swaps.

Do not confuse the original hidden body join screws with the broad plate retaining screws. If the cover has not been physically fitted to your body's current hardware revision, stop and check before applying force.

## Battery service

**Macro15:** the independent latched battery door remains accessible in the flat panel and the candidate angled bases via the native through-aperture. Lift the device off the desk, remove the single door-retaining M4 screw, gently tilt the door around its retained tab (~8–10°), slide it about 1 mm away from the tab along its own length, then lower it. Reverse to install. The native latch/slide/downward sequence was sampled at 25 poses with zero geometric overlap; do not force it if the printed tolerance differs. Keep the broad base in place.

**Compact Macro9:** the flat panel has an independent two-screw battery door. For any angled base, remove the three broad-base screws and withdraw the base first, then remove the two battery-door screws and lift the door straight away from the body. This preserves the smooth rear profile. The proposed straight-through hatch was rejected due to a 0.383 mm rear wall and actual motion collision; it is not a service shortcut.

Before removing the LiPo pack, turn off, unplug USB, disconnect the battery lead and avoid pulling on the wires or bending/puncturing the pouch. The native measured pack clearance was checked in sampled withdrawals after disconnecting; it does not demonstrate actual lead routing, safe temperature or swelling allowance. If the pouch is damaged or swollen, stop using the device and follow appropriate battery handling guidance.

## Check the actual USB plug, not just the CAD opening

The source cable desk guard is a conservative **nominal** straight plug/strain-relief envelope from the original front USB datum: 18 mm outward reach for Macro15, 20 mm for the proposed Compact Macro9 USB datum. These are not measured cable parts. A positive number means this model envelope clears the desk; a negative number means it crosses the desk. It does not establish electrical or purchased connector compatibility.

| Base | Macro15 guard-to-desk | Compact Macro9 guard-to-desk |
|---|---:|---:|
| 15° | +0.81 mm | +0.48 mm |
| 30° low | −3.63 mm | −4.46 mm |
| 30° raised | +2.37 mm | +1.54 mm |

The 15° values are marginal: measure the actual plug's connector shell/overmold width, height, outward reach and rigid strain-relief length, then check it against the installed opening and desk before applying pressure. Start unplugged on a flat table, then test the real cable with no load on the receptacle or kinking. A sufficiently short or right-angle cable may work for low 30°, but is not guaranteed. Bluetooth avoids the wired constraint while tilted.

The Compact Macro9 front closure/controller remains a source review candidate: the proposed native 13.2 × 6.4 mm plug approach cleared the new front opening, while the older 13.2 × 8 mm conservative envelope overlapped the unchanged plate. The actual purchased PCB, plug and full wiring still require fit/verification. Re-check the cable once the final front is chosen.

## Stability and release check

Native geometric contact hulls were modeled with 200/400 g assembled mass scenarios, different effective infill/body mass distributions and a 3 N vertical/normal press at actual key positions. The minimum modeled hull margin was positive for 15° and 30° (not a measured load rating):

| Base | Macro15 min margin | Compact Macro9 min margin |
|---|---:|---:|
| 15° | +29.99 mm | +22.69 mm |
| 30° low | +9.80 mm | +11.98 mm |
| 30° raised | +8.50 mm | +10.47 mm |

Print and verify on the intended desk with the installed electronics/battery. Press front and rear row keys, corners and normal repeated keypresses; check sliding, rocking, tip tendency and cable pull. A modeled 3 N normal press requires static friction of about 0.160/0.114 at 15° and 0.329/0.230 at 30° for 200/400 g respectively. Actual mass, friction and impact loads are unmeasured. Avoid use until the assembly behaves predictably.

**Why no 45°:** the actual native CAD fits and raw topology was clean, but nominal steep variants had negative minimum press margins (Macro15 −20.90 mm; Macro9 −5.15 mm). Raising the front for the cable made them worse (−25.20 mm/−10.11 mm), even though the nominal cable envelope cleared. Compact steep variants also moved two or three tool exits to the rear. The 45° study is not a released printing option.

## Source proof references

The guide is based on the actual native geometry and source-only proof checkpoints dec26-native-30-continuous-wedge and dec26-native-tilt-angle-family, including raw topology, exact source mating/screw/driver, door/pack withdrawal, geometric layer and modeled stability reports. The compact body source is dec26-macro9-compact-wireless-modular, dec26-macro9-compact-wireless-M4, and dec26-macro9-compact-wireless-service. No permanent CAD download URL is asserted here; use artifacts generated from the matching repository revision.

Source-only checkpoint revision confirmed by the project integration review: repository WaylonWalker/zmk-config-42block, branch feat/portajohn-v22-native, commit a3aa6aeae28826c1612ba841fed81b34b90f6c67. Paths: cad/v22/dec26-native-30-continuous-wedge/README.md and cad/v22/dec26-native-tilt-angle-family/README.md. These are source/proof documents, not promised permanent STL downloads.
