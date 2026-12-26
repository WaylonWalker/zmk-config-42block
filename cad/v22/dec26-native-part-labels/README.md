# Native part identification and revision labels

All independently printable TickleMyKeys parts and coupons require a source-native ID before promotion, not an image caption or painted decoration. `TMK-#### R##` is canonical. Catalog owns stable numbers and revision history. This module supplies reusable native BRep text geometry, caller-nominated nonfunctional face, safe volume, actual guard witnesses, print-aware orientation and exact material checks. Existing unmarked product parts are not magically marked by this infrastructure.

## Actual proof

TMK-9090 R01 is the reserved generic helper fixture (not a production keyboard part). It has native engraved bold ID and revision on an explicit upper flat, with independently guarded fastener and wire features. The exact source font DejaVu Sans Bold SHA256 a4c5bc453ca281d90ea079e596da7ae0dfeb5777497c29ec254e76d97ff6f890, nominal6.4mm font, actual uppercase/digit line height4.84mm, .8mm explicit between-character tracking and .8mm disk opening target, actual .45mm engraving, ≥1mm native face land. Actual removed material52.01742553878371 mm³, added0, original-intended/actual directed difference0/0, unchanged guard directional differences0/0, exact STEP reload0/0, independent untouched STL passes one component. The .8mm target screen rejected nominal6.0 font on digits 9; we increased font size, not lowered the gate. Generic fixture no physical fit or print certification.

Source-only observed proof is `evidence/TMK-9090-R01-label-audit.json`; the local raw path is redacted to filename only. The original private STEP/STL proof was saved separately. `render_part_label.py` creates an actual raw triangle depth view in the selected label plane, using the audited STL SHA. It explicitly false-colors real surface depth; no painted label, no false photorealism. Fixture print pose is identity so canonical raw already corresponds to bed print orientation.

## Reuse with native CAD

Use `LabelSpec(**json.load(...))` (example `generic-label-spec.json`) with caller's actual source shape and exact original planar CQ Face:

    from part_label import LabelSpec, Guard, apply_label, export_verified
    spec = LabelSpec(**config)
    new_part, audit = apply_label(
        source_part, spec, selected_original_face, explicit_safe_region,
        guards, explicit_static_ttf_path)
    export_verified(new_part, source_part, audit, private_new_output_dir, validator_dir)

Provide an actual caller-known safe surface description, world origin on that plane, exact outward normal, orthonormal local baseline axis and proper 4×4 rigid model-to-print transform (including bed grounding). The full actual projected glyph footprint and expanded rectangular edge-land region must remain on the original selected face, complete intentional cutter including overshoot must remain in native safe region; exact contact depth and changed material are independently measured. The required guard dictionary keys are marker/seat/mate/fastener/wire/route. Each is an actual native volume guarding that feature, or explicitly reasoned not-applicable `Guard(not_applicable_reason='...')`. Use guard volumes sufficient to cover actual interfaces and tolerances; a missing or incomplete witness cannot certify a function. Both changed intersection and exact directed material in each provided guard must be zero. Labeling is not an excuse to cut thin floors, functional mating surfaces or modify protected micro-markers.

Label formats:
- `full`: TMK-#### R## on one line.
- `stacked`: full TMK-#### and revision on two lines; caller specifies `revision_offset_y_mm`.
- `compact`: #### R##, only with explicit catalog mapping to canonical identifier, never silently shorten; use the same ID for that part.
- `side_mark` L/R/C/S optional, explicit registry identity.
- Fit metadata is explicit actual `fit_profile` tight/standard/loose, signed `clearance_value`, `clearance_unit: mm`, `fit_dimension` (e.g. CLR means documented receiver-tool expansion, GAP means assembled gap). Never infer one dimension from another. Optional `print_calibration` adds actual numeric text, with explicit line position and size, or `calibration_with_revision` combines it with stacked revision. Catalog fit variants must have separate stable IDs and numerical source evidence. Do not imply fit if not measured/authored.
- Engraved subtracts actual glyphs to `depth_mm`, verifies full-depth intact underlying label land; embossed unions actual glyphs with real root contact and verifies added-only material. Engraved generic proof is validated; embossed full coupon generation has not yet been validated. Both require existing valid single-solid part and unchanged functional witnesses.
- Default .4 nozzle policy: actual label line height ≥4mm, target .8mm projected stroke/counter/character and line gap, ≥1mm edge land; source font may require larger nominal size and actual footprint. Use 1–1.5mm or 2mm if part-specific constraints demand. Disk opening requires connectivity and ≥65% area per actual glyph component and non-tiny counter; not exact mathematical microscopic stroke width, no slicer or physical assurance. .2 nozzle exception still requires caller-specific calibrated proof. No automatic scaling to fit.

If a tiny body lacks safe space for full or approved compact text, block label qualification. Source-native integral badge/land may be separately qualified for nonfunctional volume, material/support/assembly changes before applying label; separate packaging tags cannot be called embedded labels. Upward-facing print surface is required by the current helper; sideways/downfacing print feature approval is not implied.

`export_verified` retains canonical native STEP/STL, rechecks actual STEP roundtrip and standalone raw, validates actual print pose and exports additional direct native `labeled-part-PRINT.stl` for nonidentity pose with separate independent raw checks. The existing generic fixture identity proof was generated before the additional explicit print-file metadata fields; source test validates rigid native transformation but full rotated print export is not yet physically certified. Actual labeled-part raw may be used by the native catalog renderer; its selected-plane raster currently expects the canonical native STL. Do not transform mesh bytes to obtain proof.

## Reproduce

Install CadQuery 2.7, NumPy, SciPy, Pillow and fontTools. Use the actual selected static TTF font source file. The helper rejects missing characters, unsupported variable/color/web fonts, family mismatch, invalid overlapping outlines and unusable stroke; explicit OCP font path Init, no font fallback. Fonts with invalid native outlines may need separate verified vector normalization; no silent font substitution.

    python -m unittest -v test_part_label.py
    python generic_coupon.py --font /path/to/DejaVuSans-Bold.ttf --validator /path/to/repo/cad/v22/swarm-validation --out new-proof
    python render_part_label.py --stl new-proof/labeled-part.stl --audit new-proof/label-audit.json --out native-label-depth.png

The print proof must stay linked to the actual part/revision/fit/pose and raw/source hash in catalog, not reused for a different fit variant. Actual independent raw checks do not replace full physical, support, fit and global triangle-intersection qualification.

## Owner-approved nominal-offset fit labels
For a nominal receiver expansion .25mm, actual tight .15, nominal .25, loose .35, set explicit `fit_profile`, `fit_dimension:"CLR"`, `clearance_unit:"mm"`, `nominal_reference:0.25`, `signed_delta:-0.10/0/+0.10`, `clearance_value:0.15/0.25/0.35`. The strict helper checks actual equals nominal+delta, fit profile sign, and exact dimension/unit. With `fit_display:"nominal_offset"`, `label_format:"stacked"`, `calibration_with_revision:true`, `side_mark:"C"` and `side_mark_with_revision:true`, generated second lines are exactly `R01 -0.10 .15 C`, `R01 NOM .25 C`, and `R01 +0.10 .35 C`. Label text deliberately omits the unit and dimension for this compact owner-approved format; complete catalog audit records CLR and mm with actual nominal/delta and no ambiguity. Numeric clearance is not assembled seam gap. No arbitrary free text override. Empty native guard intersections now compare exact material zero instead of attempting Boolean on a null TopoDS shape; any positive side remains a strict directed difference.

## Jost Bold vs DejaVu Sans Bold
Direct pinned Jost source TTF SHA91be837d… fails native outline validity for the ID. A genuine fontTools/Skia vector contour union of the actual selected original glyph set is permitted (no font substitution); use `normalize_part_label_font.py --font ORIGINAL.ttf --spec label-spec.json ... --out LABELS.ttf` with all actual source label specs. Supply `font_original_path=ORIGINAL.ttf, font_normalization_manifest=LABELS.json` to `apply_label`, plus derived font path as its explicit primary `font_path`; helper validates original/derived hashes, font family, glyph-name mapping and exact normalized coverage.

Actual equal-cap-height4.84mm comparison (DejaVu nominal6.4, Jost normalized nominal6.4714) found DejaVu ID/NOM/tight pass .8; loose plus fails; Jost all four lines fail .8 on digit5 but pass .4. At normalized Jost nominal6.8 (actual ID height5.086mm), original font source SHA91be837d35c480fed6cf2eeab95f78f5d868dbce9bdfcbfcc065bd053be47f1b, label-specific derivative SHA4684743274cf87df864732c78285895cc474402587a4123899adb3f6046a3384, all four strings pass .4/.8 connectivity/retention and actual native counter-wire-aware projection. Widths 36.275,49.261,46.924,50.589mm respectively; add actual caller edge land. Native counter-wire count is independent of raster, extra <=4-pixel raster artifacts reported; missing native counters or larger extras reject, no actual counter omitted. This is actual source-native font outline proof, not a printed-part fit qualification. Jost is recommended aesthetically at the slightly larger validated nominal size where real label space permits; actual printed part remains separately verified.
