# Dec 26 — native stacked thumb wire routes, actual right case

**Bounded native CAD stage accepted, not complete production case.** Actual prior source-generated native right case with all three regular wire rows, then actual native source-axis thumb row and three source column connectors with independent original hand-specific vertical axis level controls. Original geometry never used as CAD operand. Source author operations reconstructed as editable native paths and genuine native copies/unions/cuts. Original R1 body MID_CAP_EDGE finish unresolved, sharp native miter interim; no copied surfaces, deleted components or mesh repairs.

- Thumb row source Sketch48/52, Sweeps21/22, branch Sketch49–51/53–55: native Ø2 trunk constrained 19 pitch, ±8 thumb yaw, 6/1mm end extensions, source branch key-local x+6.5/y7→14/z.9. Column source Sketch58/62/Sweeps25–30: authored regular x offset−8, right fixed y−4 descent / left own stagger−3, source .8 entry expansion, 8mm terminal leg, exact source-measured actual local terminal x−7.9028278026487/y5.49. Source referenced edge-point terminal reconstructed via explicit measured source datum, not copied source solid.
- Original FS later Transform57..72 copy/Boolean29..35 unions and independent actual original analytic cylinders show source rows both at z −.1,.4,.9; right columns −.1,.4,.9,1.4,1.9; left columns −.1,.4,.9,1.9. Native stacked tool unions reproduce measured source vertical levels separately by hand. Both native complete source thumb tool unions valid one. Source tube top2.9000001, exact tool intersection all21 marker guards and switch seat z≥3.0 zero each hand. Independent original owner raw transverse interior samples 1053 total, 24 odd-reference-ray ambiguous (flagged, no definitive mismatch), **1029 unambiguous all absent material**. Source original R1/corner boundary contour and terminal machining remain approximate where explicitly stated.
- Actual source right regular+stacked thumb case full direct native combined cut passes valid one solid, removes481.624744mm³, final291262.471323mm³. Direct raw757654 triangles /378581 exact vertices, zero degenerate/boundary/nonmanifold/winding, one connected component. Actual native seat guard z3.0–3.15 before190.303628542985, after190.303628542987mm³, Δ2.3e−12 (numeric). Geometric support normal near-horizontal1447.328mm² (inherited switch roofs plus source tube crowns), not physical slicer/printing proof. Left actual full thumb cut not certified here (left native tool and source geometry only).
- Shared fourth logical row return source Sketch47 fourth path / Sweep23 / Transform56 z=.8: source 63mm legs, local x45.2, actual world bar y59.819592219 x±39.161681742, joins source side thumb row tools with positive native overlap1.881484/1.881435mm³, one connected nominal native union. Original R1 body edge unresolved. Actual center source case integration separate.
- Historical firmware logical P1.06 thumb row, source six logical thumb columns; physical connections not assumed from shared cavity. Static proposed OD1mm insulated wire +.15mm/side native guard radius .65: row center z=.65, column z=1.95, all 8 guards exact containment in source stacked cavity, all distinct native guard intersections zero both hands, nominal vertical insulated clearance .30 and floor clearance .15. This demonstrates geometric two-height packing, **not electrical isolation, physical pad mapping, bend/material/installation, service plate, solder, or print fit**. Actual native tangent-curved wire guard radii .8/1/1.5mm fit all six thumb column paths, R4 only one; historical target R4 is NOT established. No recommendation to violate actual wire manufacturer's minimum bend radius. Source cavity shared open underside routing and proposed assembly require real print/slicer/physical validation.

## Reproduce

Dependencies Python + CadQuery 2.7/OCP, NumPy/SciPy, Matplotlib for visual diagnostics. Supply the previous **source-generated native** `right-all-regular-miter.step` from `../dec26-right-rows`, not an original Onshape reference.

```
python -m unittest test_thumb_source.py
python build_thumb_stacked.py --side right --input-native-case /path/to/right-all-regular-miter.step --out /tmp/thumb-stage
python audit_raw_stl.py /tmp/thumb-stage/right-regular-thumb-stacked-miter.stl
python print_geometry.py /tmp/thumb-stage/right-regular-thumb-stacked-miter.stl /tmp/thumb-stage/support.json
```

`wiring-native/` contains authored source feature tools, actual case integration and separate static wire/cavity/return diagnostics. Their development-relative `out` folders can be populated from generated output, or use explicit portable CLI wrapper above. `reports/` numerical evidence only; no original or generated STEP/STL/mesh binaries tracked. Original reference diagnostics optional, never part of generation:

```
python wiring-native/thumb_stack_original_contour_audit.py --reference-left-stl /path/to/authorized-left.stl --reference-right-stl /path/to/authorized-right.stl --reference-center-stl /path/to/authorized-center.stl --out /tmp/reference-qc
```
