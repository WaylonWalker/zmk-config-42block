# Macro15 — full-depth column trunk and dedicated full-depth side row trunk
Source-native, photo-inspired full MX design in progress. This replaces shallow slack groove and small side pocket studies. Body dimensions are estimates: 134 × 141 mm, 18 mm solid body and separate ~2 mm cover. Existing board/cell/wire product dimensions remain unmeasured. The illustrated body is not a complete released print design.

## Latest proof
- Actual full-depth horizontal native column trunk: 104mm straight span × 8mm width ×14.4mm depth, 10mm-diameter turn bulbs, native 45° peaked roof. Gross volume 11,362.45mm³. 3.6mm top web, 10mm nominal side web. Actual five native MX keys @19mm pitch bounded strip is one solid; exact Ø0.05 marker volumes each 0.0009817477042468mm³. Unmodified raw STL 193,830 triangles, no topology defects. Upright 0.2mm geometric support screen: zero unbounded, maximum 8.4mm prior switch roof. No slicer or physical verification.
- Separate actual native row trunk follows a genuine curved R4 swept peaked profile, 4.5mm wide ×14.4mm deep, 6,399.9mm³, 3.6mm top web, 2.75mm nominal outer web. It bypasses left end of column trunk without touching it. Actual hardware preflight: two distinct trunk cutters overlap exactly zero; column enters native nRF tail 286.51mm³ and row enters actual nRF bay 138.20mm³. Both zero against battery/latch/M4/power/reset and four M4 guard stations. Native nRF retaining post intersections zero; nearest 0.525mm, requires tolerance/physical test. Three row guide connections actual volumes 8.639, 8.639, 4.320mm³.
- Actual native three-vertical-key bounded left-edge coupon includes full-depth both trunks (column partial in crop), native local nRF access crop, 3 row traces/branches, leftmost column guide, 2 required crossover pockets. One solid, 125,124 triangles, zero topology defects, 3 original Ø.05 markers preserved. Review sample only. Source deep_row_coupon.py skips unnecessary rear crossover, earlier generated side proof had rear crossover; corrected by restoring only native local analytic stock (6.8495mm³), direct source reproduces design without that unnecessary operation.
- Five column guides at x_i−6.9; row traces y_i+14, local branch x_i+6.9. Actual local source-generated negative test: column guide own socket intersection 4.233mm³, neighboring foreign columns zero. Row branch own socket 1.571mm³; next-row trace foreign intersection zero. Ortholinear vertical native lower cutter overlap (59.690mm³) comes exclusively from existing common rail x−10..−8,z2..6, rail length28.5 > pitch19, not central retention.
- Ten crossings required, not fifteen (rear row trace beyond column guide termination). Native crossover +0.6mm position correction removes adjacent rail intrusion to zero. Actual two short straight Ø0.8mm nominal insulated wire envelopes at corrected crossing have 0.1mm separation, zero mutual overlap and zero outside native channel; this is NOT proof of transition bending/insulation, soldered assembly or actual wire product fit. Terminal A/B electrical assignment and diode direction provisional. Do not assign firmware from visual markings.
- Battery-specific actual M4 latch door, 2mm exterior cover and hardware-source cutters exist; actual full combined Macro15 direct runner integrated_full_depth.py remains in progress, must pass whole-case topology, interference, support, marker and real electrical/service fit. Prior bounded palm old pre-transverse roof raw failed; not released.
- Earlier photo-inspired 116×105×29mm generic placeholder variant had native 15-key raw topology proof after correction, but not desired full-depth hardware/cover design. Do not sell as final.

## Rebuild
Run Python/CadQuery. All negative modules are genuine source parametric features. Never enlarge the original Ø0.05 topology-only marker. integrated_full_depth.py rebuilds complete native candidate directly, with guard/marker gates; no imported reference. This has not completed all validation.
full_depth_coupon.py builds the bounded 5-key deep column trunk, using earlier own-generated native strip if available or generating native keys. deep_row_coupon.py builds bounded 3-key side demonstration using own native checkpoint or source regeneration; normalize_deep_row_coupon.py only records removal of unnecessary rear crossover from earlier own generated proof.
full_depth_routing.py defines native route sweeps/trunk/nominal wire assumptions. crossing_wire_fit.py, deep_row_hardware.py, route_local_audit.py are independent actual source-derived checkpoint audits, may require sibling generated checkpoint files. raw_mesh_audit.py checks exact raw binary STL, no repair; support_screen.py samples upright 0.2mm geometry, not slicer certification. 

Later bounded side-coupon support raster found a long 70.4mm X/Y span and
a 2.22mm² unbounded patch near the source nRF crop. It is not clear whether
the crop or actual electronics roof causes that result; therefore do not
release the side coupon or full body as support-free until the exact
full-body route/support audit resolves it. Full integrated assembly work
continues separately.

Owner later approved merging the row and column trunk cavities physically
into one accessible wiring junction (individual wires remain electrically
insulated). The independent separated-trunk proof above is historical;
new merged native assembly is under active validation and supersedes it
when fit/mesh/support gates pass. No need to artificially isolate channels
in plastic.
