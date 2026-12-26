# Macro9 hidden structural 6mm insert / M4×8 station — isolated engineering coupon
Provisional TMK-H6L / H6U R01. This is the **vertical structural station**, not the angled alignment coupon R02/R04 or five service stations. No full case modification or physical release.

All four positions (−38,34),(38,34),(−10,−35),(38,−34) pass exact current local source stock guards. Input SHA256 recorded in audit. Exact current nine-key native local slab world +11, lower capture source checkpoint 861b7008f577309eba4aff4ec1907b684457767b; original source `cad/v22/dec26-macro9-compact-wireless-M4/source/compact_wireless_m4.py` with lower source tools `cad/v22/dec26-macro9-lower-service-replay/source`. No generated production body. The latest nine-key local slab is separate generated evidence, not a completed upper assembly.

Original Ø12 stock, extended pilot/roof guard missing0; all nine native markers/round wire exits, five source service-tool, actual pack/terminal/controller/sled/power/cover/hatch overlaps zero. Existing lower driver, conservative Ø7.22 head and M4×8 clearance all zero. Roof conservatively ≥1.626mm plane-normal local stock witness. Seat Z7 flat, head bottom3, screw tip15. Measured brass starts at upper seam11 and ends17, straight pilot end17.5, 45° apex20.25, .5 straight extra depth. **M4×8 nominal engagement 4mm, not 6mm.** Ø6.01 observed insert guard, probable lead Ø5.16; pilot Ø5.6 trial source. Nominal upper heat-set interference22.43144mm³ expected melt, not fit proof; lead clears. Historic 4mm upper pilot with same 6mm envelope interferes38.68918mm³. Hypothetical longer M4×12 hits roof2.71957mm³; no longer screw approval or physical test.

Isolated representative axial stack (38,34) nearest well: lower 32×40×11, upper 28×26×18, native engraved IDs/R01. This sample is not a crop of full case. One native solid each, raw8056/9020 triangles each zero defects. Combined exactly 2 separate shells, 17076 tris, zero defects, 10mm gap, 70×40mm footprint, print orientations unchanged. Generic single-shell raw gate false for combined only because two expected components; expected-two-shell PASS. Native section diagram includes illustrative brass/fastener envelopes, not thread proof.

## Physical test
1. Normal .2mm layer, .4 nozzle, 3+ walls. Flat plate as exported; supports off only after actual slicer preview confirms pilot roof and flat seat toolpaths. Inspect printed hole and bearing surfaces, record material/profile. No one-wall draft.
2. First cold check known M4×8 lower slip and seat, actual screw under-head length, measured insert length/OD/lead. No forced screw. No battery/electronics near fixture.
3. Flip upper so open pilot faces up, vertical suitable heat-set tool aligned with bore, supplier/filament setting method. Set correct 6mm insert top at seam plane; never force deeper, don't use plastic as hot depth stop. Keep fingers clear, cool fully and inspect flange height, no tilt/whitening/bind.
4. Join lower/upper with same known M4×8, gently hand-start and tighten only; check seam/flat seating four directions, free disassembly. Record dimensions, gentle repeat cycles and creep if no damage. No exact torque recommendation or force test without dedicated sacrificial calibration. Do not use longer screw or over-tighten.
5. Five existing service stations remain 4mm insert design, require individually verified supplier hardware. No 6mm service approval. Full upper bay, closure/shoulders, reset, actual assembled wire/physical/slicer tests remain required before whole-case release.

## Reproduce
CadQuery 2.7.0, NumPy/SciPy, Matplotlib, DejaVu Sans Mono, exact artifacts and source tools:
```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -B -u hidden_station.py --source <lower-source> --lower <lower-output> --upper <nine-key-output> --wire-source <nine-key-source> --hardware <measured-insert-output> --out out
python -B combine_render.py out <lower-source>
```
Source checkpoint contains two exact scripts and compact actual audit JSON only. Separate private proof archive includes generated native STEP/STL, combined plate and guide. No physical heat-set, supplier tolerance, torque or print qualification claimed.
