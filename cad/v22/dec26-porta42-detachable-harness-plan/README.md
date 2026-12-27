# Porta John 42: detachable matrix harness integration plan (a9865cd)

**Design direction:** Keep the right-hand controller carrier and all original switch pockets, including the trusted V9a negative/marker, as they are. Add two signal-only interfaces (one at each detachable seam) and a passive center interconnect, not a new custom controller or 42 individual socket plugs. This is a source-coordinate and packaging **prospect**, not actual BRep fit or release.

## 1. Actual matrix topology and seam partitions

Source `config/boards/shields/42block/42block.overlay`: 4 row inputs with pull-down and 12 column scan outputs (COL2ROW), 42 assigned key positions. Row GPIOs R0–R3 = P0.10, P0.09, P1.04, P1.06. C0..C5 = P1.11, P1.13, P1.15, P0.02, P0.29, P0.31 (left); C6..C11 = P0.17, P0.20, P0.22, P0.24, P1.00, P0.11 (right). This is committed logical GPIO mapping, not confirmation of clone PCB silkscreen. Native geometric row indices 2/1/0 are rear/middle/front; the historical keymap's visual order is R0/R1/R2 rear-to-front, an intended mapping to verify against actual original wiring before making a production pin table. Native source thumb R3 is P1.06. Physical left inward column index maps C5 down to C0; right inward maps C6 up to C11. The source thumb columns confirm this mapping for the innermost 3 per hand.

All 16 unique controller nets are retained. Prefer the existing right holder/controller position over moving active electronics into the occupied center.

```
LEFT 21 keys + local diodes         CENTER passive harness           RIGHT 21 keys + controller
R0–3 + C0–5 ----- J-L 12way ------- R0–3 + C0–5 ------ J-R 14way ---- R0–3 + C0–5 + local C6–11
                                     (conditional right crossover C6–8 go from J-R into center)
                                    separately: battery/reset/power, not key matrix connector
```

- J-L crosses **10** nets (4 common rows and 6 left columns).
- J-R crosses **10** nets in the same pass-through if all right socket/diode assemblies belong to right section. Right six columns remain local. There is no need for a center-to-right 16-way trunk in that case.
- Actual native center source `dec26-center-equivalent/README.md` proves cutter intersections at keys **1/3/4/21 on each hand**. By source layout, rear physical inward columns2/1/0 and inner thumb physical column0. For the right those are C8/C7/C6 and C6 again. If any such switch/socket/diode is truly located in the center, carry the corresponding right-column subset (up to 3) over J-R. Then J-R needs up to **13** populated contacts, not 10. Left center crossover nets are already present in J-L/J-R pass-through. Actual cutter crossover is not evidence of socket ownership; owner-verified local retention and complete removal must determine ownership. If socket spans both case solids, prove it can be removed without desoldering or redesign only external service interface; never alter V9a silently.
- Reserve **12-way left and 14-way right** provisionally. Different count prevents L/R cross-plug. If exact ownership establishes all right sockets are on right, both can use 12-way but physically discriminate via anchor location/keyed housing provision and label; no same-size cross-fit assumption. 54 future (5 rows + 6 left columns + up to 3 center right) may require 14 contacts, consider 15 with spare separately. 36 is 9 per side before center-ownership extras. No final extended firmware assumed.

Proposed **logical pin contract** (both connector positions 1 through 10 same):
1 R0; 2 R1; 3 R2; 4 R3; 5 C0; 6 C1; 7 C2; 8 C3; 9 C4; 10 C5.
J-L pins 11–12 NC. J-R pins11–13 optional C6/C7/C8; pin14 NC. These are new connector assignments, not current source electrical hardware. Check continuity/polarity and mark connector pin-1 side from actual supplier drawing. Center pass-through must preserve one-to-one R/C nets; no passive commoning among columns or between rows. The right local C6–11 still come from same controller outputs even if 3 are duplicated across seam for center-owned sockets.

## 2. Source coordinate data, not clearance claims

Run `python derive_source_coordinates.py` to reproduce numerical source geometry. It uses the source layout, original U paths and V9a rail ellipses, not a new CAD shape. JSON retains all source points with exact source precision. Values below rounded only for readability; world mm, Y rear +, Z from original flat bottom.

| Source old U | Right source opening XY/Z | Left source opening XY/Z | Rear crossbar y | Polygonal axis length |
|---|---|---|---:|---:|
| geom row0/front | 57.412,20.111,.9 | −57.412,20.111,.9 | 63.820 | 195.527 |
| geom row1/middle | 55.426,39.007,.9 | −55.426,39.007,.9 | 67.820 | 163.933 |
| geom row2/rear | 53.440,57.903,.9 | −53.440,57.903,.9 | 71.820 | 132.340 |
| thumb | 45.747,−2.835,.8 | −45.747,−2.835,.8 | 59.820 | 204.323 |

The three regular side inner axes explicitly extend to local ±59.2 and these actual source U mouth datums. Center paths are diameter2, regular z.9 / thumb z.8, source R1 miter finish unresolved. Thumb wire candidate guard row z.65 and columns z1.95, proven separate nominal volume. Total original four center U polygonal axes **696.12mm**; this is an engineering geometric path length before fillet correction, termination or service slack, not pre-cut wire length.

Actual center crossover key centers right (left is mirrored world X, opposite yaw; cutter remains nonmirrored):
- key1 (102.600,57.037,yaw6°), C8 candidate
- key3 (84.540,47.095,6°), C7
- key4 (65.644,45.109,6°), C6
- key21 (56.548,−14.659,14°), C6 thumb.

Regular column rail axis derived from source V9a ellipse x−9,z4, y-start10.79 and 28.5mm extrusion along local −Y. JSON lists the nominal forward rail axis endpoints for all 12 columns, including asymmetric left nonmirrored cutter offset. These are **geometric cavity axes**, not physical copper ends or actual solder terminal sites. Do not route imaginary taps straight into retained internal stock. Actual source positive terminal alignment unverified and trusted physical socket negative is fixed.

Source analytic original seam front Bézier (collinear constraints after source trim) at Y−40,−36,−34,−30,−27 has right X56.654,55.658,55.159,54.162,53.415; left mirrored. These are real nominal seam centerlines, not safe cut stations. Source stock front Y−48 between X±95; **Y−60 at X≈61 is outside original center stock**, reject that tempting connector location. Historical front seam M4 station around ±57.277,−42.5, z12.5, rear ±108.588,72.5,z16; old actual guards and joint successors not assumed equivalent to new measured M4 insert OD6.01×6.0. Original side USB pocket reference world (180,−60,0), local X−62.1..0,Y±17.1; actual controller carrier + pins still need exact board identity and mechanical stock proof.

## 3. Proposed placement and service design

**First search region, not final bay:** inside center palm front, two mirrored anchors centered approximately (−30,−34) and (+30,−34) at underside, mated long axis along Y, cable release toward respective side along ±X. This keeps housings *away from* structural seam and puts only flexible pigtails through a narrow service opening. Initial local search rectangles 24 mm across Y × 30 mm mating/departure X × 8 mm shallow working envelope above base; left 12-contact body and right 14-contact body both within nominal width, not verified within actual shape. A real PCB, retaining bracket, connectors and wire bend paths may demand more space. The prior two-key diagnostic proved only 24 × 30 local generic bay, three Ø1 guards and entire rectangular 0–5mm sweep; don't treat it as actual 42 fit or 20/23 wires proven.

Candidate portal at native original seam near (±55.159,−34) or (±54.162,−30), not a selected final hole. Recompute exact local tangent and release direction (front seam slope). Outboard side cable candidate route search points around X±74, Y−35, X±110,Y−48, then on actual palm toward right controller X~118–136,Y−60. These are **prospective routing waypoints**, not actual native channels or accessible endpoints. Check all exact source V9a tools, cap rim, root stock/wall, source latch/reset/power/front insert, M4 approach/collar/driver, bottom plate bosses, hidden access, battery door movement and body split before using even one coordinate.

Center routes:
- Four shared rows retain existing individual U channels where using actual source endpoint-to-endpoint wire fits; local flexible pigtails may need to fan toward proposed front bay. Do not assume a single 14mm open lane merely because 4 U channels are spaced4mm apart.
- Six left columns need their own verified center pass-through. Search broad front cross-center lane around Y−34 only after exact reset/power/front insert/plate guard test; alternate rear peripheral region above battery (Y≈48–71) comes with existing U returns, rear M4 and pointing module conflicts. No new trunk through pouch or another occupied void. Use separate insulated leads in any physically shared cavity, with distinct guard and bend radii. Existing Ø2 source channels and compact289 3.5mm widest shared route cannot hold complete loom.
- Backup center-controller architecture would have two hand-local 10-wire interfaces and no pass-through of left cols to right, but moves active controller into occupied center. Do not prefer without physical candidate. Preserve right side carrier.

### Mechanical cross-section

3M3365 28AWG stranded ribbon thickness .889 ±.076mm, 1.27 pitch; 10/12/14 cores widths12.70/15.24/17.78 ±.254mm from manufacturer. None fits existing individual Ø2 / compact shared3.5mm. New broad straight lane guard for 10 about14×2mm /12 about16.5×2 /14 about19.1×2 (manufacturer tolerance + 0.5mm side/top/bottom allowance, not actual print fit). Never force sharp in-plane fold or use ribbon as hinge; use appropriate IDC termination board or fanout to approved round wires before plug. Ribbon jacket compatibility with miniature crimp is **unverified**.

Discrete wire guard estimate, design diameters **1.0 to 1.3 mm** (actual .7–1.0 jacket must be measured and toleranced), gap.1, edge.2 mm each, one layer:
- 4 rows: 4.7–5.9 mm wide
- 6 cols: 6.9–8.7mm
- 10 mixed: 11.3–14.3mm
- 13 mixed: 14.6–18.5mm
- nominal lane height 1.4–1.7 mm. Stacking 5+5 reduces width to5.8–7.3 but grows height2.5–3.1mm, before bend/cover. Actual guard shape/channel geometry and source support-free print matter. No shared bare bus or loose wire pinch.

Do not create a broad horizontal roof over the new bay. Support-free underside-open/peaked roof can rise 12mm over 24mm wide lane with 45° slopes (8mm working shoulder +12 peak =20mm); actual existing stock height23 nominal, local keywell/seat/curvature and screw/pack guards still must clear. Trim service pit layout rather than adding inaccessible supports. Maintain original plate and separate battery service opening.

### Access and strain relief

- Mount JST headers on fixed passive carrier with solid two-sided retention; insertion force transfers to PCB support, not solder joints or case seam. Add real keeper and separate flexible wire clamp on each housing-side anchor, no hard sharp edges and no solder or rigid copper spanning detachable parts. If inline alternative, capture plug shell using removable keeper without blocking latch.
- With USB and battery disconnected, remove bottom cover, latch accessible from underside, unplug one side before loosening joint screws, free plug/lead and only then split mechanically. Full plug extraction + side separation must never tension wires or force unsupported solder tabs. Keep board clear of M4 head and driver, actual heated tip and post-installation tightening path; shared cover must not pinch.
- Reserve design slack initially 15–25mm *extra per pigtail* for physical assembly; actual chosen route must show constant cable length (within measured tolerances), full actual latch/plug stroke and bend radius from wire supplier. 5mm earlier generic envelope motion is a screening stroke, not manufacturer's latch spec. Simulate 0, fractional, full release and side withdrawal while stationary anchors remain fixed; use actual deformed whole bundle, pairwise clearance, allowable curvature, and independent strain relief. If the plug must move closer to anchor, verify slack can bow into safe volume rather than getting crushed. No direct board pull on wires. Actual removal order and force need physical demonstration.

## 4. Primary connector dimensions and projected BOM quantities

| Manufacturer family | Selected candidate parts | Actual manufacturer dimensions / limitations |
|---|---|---|
| JST GH 1.25mm W-B, positive lock | Left GHR-12V-S + SM12B-GHS-TB; Right GHR-14V-S + SM14B-GHS-TB. Crimp terminal SSHL-002T-P0.2 (NOT SSHL-003). | 12: plug width16.25mm, header18.25; 14: plug18.75/header20.75. Side-entry mated depth7.15mm, height4.35mm above board; refer to exact reference drawing and mounting-pad geometry. 26–30AWG, round finished insulation OD0.76–1.0 mm. Verify actual insulated wire OD; no crimp of dead-soft bare 24AWG. Keyed lock prevents reversal, circuit count prevents left/right mating: chosen. |
| Molex Micro-Lock Plus 1.25 W-W (boardless) | 5-row plug2145252051 ↔ receptacle2145260501; 6-col plug2145252061 ↔2145260601; right 9-col plug2145252091 ↔2145260901 if center ownership adds 3 cols. | Exact widths10.75/12/15.75mm; 6mm height; mated length14.85 without TPA or19mm with 214528 retainer. Male crimp2145241000 26–30AWG; verify matching female crimp and retainer in supplier spec, no assumed field fit. Four connectors total (two per seam) vs preferred two GH. |
| 3M3365 ribbon (optional straight trunk) | 10, 12, 14-conductor cable, correct IDC/breakout board | Stranded, 28AWG, 1.27 pitch; no proof of direct GH crimp compatibility. Not a substitute for plug housing or battery connectors. |

JST GH projected per-unit purchasing quantities for one assembled 42 prototype: two headers, two matching housings, **20–23 populated crimp contacts** plus five-to-seven process spares (25–30 total; alternate unused circuits NC), one passive interconnect PCB or two tiny anchored boards plus center harness, two connector keepers plus 2–4 strain-relief points and protected cable sleeve/label, 20–23 insulated pigtail conductors at interface ends plus center pass-through lengths. Preserve local existing 24AWG matrix bus and 42 known 1N4148 diodes as baseline. A minimum straight center interconnect span between (−30,−34)→(+30,−34) is 60mm; six cols alone ≥360mm total conductor before routing. If original four U paths retained, center row paths total ~696.12mm before gathering/service and leads; therefore budget actual cut lengths only after native routing, not a claimed finished harness. Separate battery connector excluded pending actual identified board.

Projected **BOM count range**, not market price: 2 locking connections / 2 boards or one shared carrier, 20–23 populated contacts (25–30 process quantity); alternative 4 locking inline connections and 40–46 paired male/female contacts. For planning-only cost sensitivity, suppose two plug+header pairs cost $2–6 total, contacts $0.10–0.35 each × 25–30, passive board(s) $2–6, wire/strain relief $1–4: **$7.50–26.50 illustrative incremental cost**. These are hypothetical inputs, not quotes or available product prices; excludes shipping, assembly time and tooling. Replace with actual landed quotes after design verification, not before. No shopping/order.

## 5. Prospective exact test sequence

1. Generate exact 42 current native left/center/right + actual installed plate, battery service, current joint geometry and measured insert/screw/tool. Source pin manifest; exact source ownership of all crossover actual switch retaining walls, terminals/diodes and motion with part removed. Check local switch source cutter and marker protected before/after.
2. CAD screen candidate service anchor bays using manufacturer dimensions as actual guard, then real matching connector positives and board with supplier native drawing/part IDs (not invented shapes). Require exact full stock coverage for board/keeper, intended mouth clear and no overlap with actual key, cap well, spread/insert, roof, wall, driver/heater, plate/clip/boss, hardware/pack/door/reset/power. Keep metal parts insulated. Report exact min wall and material change.
3. Route all 10/10–13 physical wires, correct 16 unique logical nets, source bus/row and column endpoints, separate wire guards. Test every distinct pair and obstacle; no collision with retained source region, no marker change, do not infer contact by a guessed positive CAD. Test actual complete plug release and stationary pigtail flex and mechanical side separation, plus board extraction/16 matrix nets, separate power and reset. Solder tail witness only contact proxy, not electrical or physical solder proof.
4. Native one-solid raw STL/topology gates, source starting geometry untouched, confirm actual support-free slicer preview and local bridging. User trusts V9a; no request for another switch coupon. Build one full current-source assembly pilot after exact hardware/firmware checks. Test unpowered harness polarity, continuity/shorts, strain relief, keypress/chords and repeated service; USB-only first, battery after identified controller/approved polarity and charger.
5. Record part IDs, conductor lengths including actual service slack, exact BOM, error-proof route labels and assembly time. Approve manufacturing only when full integrated native and physical checks pass.

## Source provenance

Commit a9865cd, source files:
- `config/boards/shields/42block/42block.overlay`, historical `42block.keymap`.
- `cad/v22/dec26-wire-plate-guard/{layout_exact.py,wiring-native/center_return_native.py,wiring-native/center_thumb_return_native.py,wiring-native/row_route_native.py,wiring-native/left_row_route_native.py,wiring-native/thumb_column_native.py}`.
- `dec26-center-equivalent/README.md` actual crossover keys1/3/4/21; `dec26-native-routed-ci/README.md`, `dec26-center-thumb-u/README.md`, `dec26-wire-plate-guard/README.md`, `native-proof-ci/build_component.py`. Existing raw hand artifacts and historical center thumb have independent native proofs, not current fully merged source assembly.
- `dec26-compact-full-source-ci/lower_v9/rail_web_v9.py`; `dec25-swarm/case-full-42/{seam_native.py,case_outer.py}`; `dec26-connector-service-provisional/README.md`; `dec26-removable-matrix-margin-v2/README.md`; `dec26-measured-insert6-source/shaft-native-proposed-audit.md`.
- [JST GH manufacturer catalog pages2–3](https://www.jst-mfg.com/product/pdf/eng/eGH.pdf) and [product spec](https://www.jst-mfg.com/product/index.php?lang=2&series=105).
- [Molex actual plug series](https://www.molex.com/en-us/products/series-chart/214525), [receptacle series](https://www.molex.com/en-us/products/series-chart/214526), [mating drawing](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/214/214525/2145252041_sd.pdf).
- [3M3365 official cable drawing](https://multimedia.3m.com/mws/media/22052O/3m-round-conductor-flat-cable-050in-3365-series-ts0080.pdf).
- [Actual genuine nice!nano manufacturer setup](https://nicekeyboards.com/docs/nice-nano/getting-started/): B± header restriction doesn't identify clone. Board exact model and battery wiring/polarity remains a separate release blocker.

No source case or negative changed. No heavy CAD or electrical spec release. Numerical source data is supplied to make the next native integration auditable, not to treat coordinate sketches as a finished physical harness.
