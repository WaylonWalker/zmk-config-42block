# Macro9: native parametric 3×3 sibling

The current conservative tapered case uses newly sketched source stock, nine native V9a source-generated switch negatives, a 60×60mm keywell, three editable row routes and three editable column guides. The housing is 111×148×18mm plus a separate 2mm bottom cover, with an 82mm-wide tapered key region. Front mechanical module positions are deliberately identical to the independently validated Macro15 hardware. This is not a scale of the 15-key case or a donor CAD import.

- Layout centers: X = -19, 0, +19; Y = -8, 11, 30; 19mm pitch.
- Source measured EEMB LP653042 pack: 43.50×29.92×6.46mm. Preserve noncompression clearance and factory lead/connector. Actual bought controller and plug still require confirmation.
- External assembly: same M4×8 SHCS, nominal Ø7.5 head counterbore and .4mm×45° mouth to Ø8.3; internal holder fastening is a separate M4 candidate under review.
- Power and reset harness share the front module geometry with Macro15; the later dedicated reset-raceway cut requires an explicit mechanical successor and guard proof, not automatic inheritance from nominal shared placement.
- Owner-confirmed matrix wire: Craftwire 24AWG dead-soft bare round copper, nominal conductor Ø.511mm. Flexible leads: BNTECHGO 30AWG silicone, nominal conductor Ø.255mm. Actual insulation OD unmeasured; preserve existing Ø.8 mechanical guard. Owner-confirmed 1N4148 axial glass package, cathode band toward row for col2row scanning. Actual wire and diode fit, insulation separation and final continuity remain physical tests.

## Rebuild

With CadQuery and the sibling `macro15` generator tree and its documented native source-generated dependencies populated, run:

```sh
cd macro15
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u ../macro9/native_tapered_macro9.py
```

This creates independent assembly-world STEP files, print-oriented raw STL files (no mesh editing), geometry and guard JSON, and assembly STEP in `macro9/tapered-native/`. The generated mesh is not a claim of physical fit or support success. Optional removable native supports require the actual final geometry audit before print composition.

The compact 108×140 alternative is intentionally separate; its shifted hardware source preflight finds no static positive interference and all nine key marker guards and four M4 mount guards clear. However, lower key-rail overlap and a battery latch-cavity overlap need explicit source and retention checks before treating it as a usable replacement. Do not release it based on footprint alone.

## Actual native audit

The body, bottom cover and door each export one connected raw shell with zero degenerate triangles, boundary edges, nonmanifold edges or winding conflicts: 424730 / 9824 / 4138 triangles respectively. All nine source Ø0.05 markers retain exact volume. All four pre-cut native M4 stock guards lose zero material, and the three installed body-cover-door pairs have exact zero overlap. Taper yields 16.965% effective stock area reduction vs a 116×148 rectangle, not an exact comparison of final printed volumes. Native support/positive hardware recheck and dedicated reset harness successor remain separate gates.
