# TMK-9061 / TMK-9062 R01 · connector service coupon (provisional)
Native source engineering diagnostic, NOT print-release or an actual keyboard section. Intentionally widened generic two-part coupon (side with two V9a switches spaced 19mm, center with localized seam). Source-only generator expects repository `cad/v22` path and reuses committed V9a in the prior threaded two-key coupon plus generic front vertical M4 lap. No imported original geometry and no mesh repair. Original measured insert OD6.01×6.00 differs from historical lap guard 6.3×4; fit not proven. GH body is conservative reference rectangle from JST [manufacturer drawings, pages 2–3](https://www.jst-mfg.com/product/pdf/eng/eGH.pdf), not a model of actual latching features.

Screened 12-contact GH versus two Molex 5/6 inline service bays; GH selected because local 24mm-wide bay can contain the proposed GH service outline while two adjacent inline bays would need 30mm. This is only a side-by-side packaging screen. New bay uses 45° roof; native center ledges support board size placeholder. Body retains exact protected source x≥−9.2mm stock. Physical board keeper and strain relief not yet designed in full and no supplier connector, printer or slicer tested.

V1/V2 native guards isolated rear row mouth tiny uncut slice x−14.91..−14.90, y23..24, z0..0.95 (0.00770717mm³). V3 source extends only the local mouth to −14.75, outside negative/protected stock; fresh full native rebuild verified:
- Side 75,430 and center 1,526 triangles, each valid single solid/raw mesh, zero duplicate/degenerate/boundary/nonmanifold/winding.
- Both original markers unchanged at full witness ~0.000981747704mm³. Original protected area exact source material unchanged.
- All three new pocket tools have exact zero overlap with both native switch negatives and all 8 translated historic lap fastener guards.
- All three Ø1mm pigtail witness guards fully contained, mutual overlap zero; lengths 19.79324,35.79943,22.62660mm before service slack; tangent arc R.8 reference.
- Conservative entire rectangular connector envelope clears both bodies at 0..5mm sampled pull stroke; actual body separation 0.1..20mm sampled clears. Board shape only placeholder clearance; not proven secured.
- 45° pocket roof, exact raw normals contain existing roof/bridge regions; slicer and physical printing unverified.

Solder points are transitions to actual native socket/row voids, not inferred physical Durock contact joints. Actual 3-wire flex/strain relief, board keeper, real GH latch geometry, physical solder and actual measured new M4 insert remain open. The numbers identify separate unlabeled diagnostic parts, not catalog active files.

```sh
python build_service_coupon.py /path/to/checkout/cad/v22
python render_service_coupon.py /path/to/checkout/cad/v22
python service_motion_screen.py  # separate bounded one-wire flex investigation
```
Use CadQuery 2.7 and existing repository requirements. Rebuild against a3aa6aeae28826c1612ba841fed81b34b90f6c67. No baseline changes.
