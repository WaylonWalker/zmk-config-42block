# Porta John e97 manufacturing evidence

This package records actual Bambu Studio slices for the exact e97 native `joined42` full-lower shell models and the two separate installed power parts available from the same CI artifact. It does not create a print release. The pinned gallery manifest labels this as engineering preview evidence: routing/controller, covers, fasteners, full center integration, physical printing, and fit remain incomplete.

## Actual slice results

See [`slice-results.json`](slice-results.json). On Bambu Studio 02.09.02.65, A1 0.4 mm, 0.20 mm Standard, 2 walls, 20% infill, supports off and auto brim:

- Right shell: 126.24 g, 15 h 59 m 27 s; 218 bridge feature sections.
- Left shell: 127.10 g, 16 h 7 m 31 s; 248 bridge feature sections.
- Separate power holder: 0.82 g, 8 m 52 s; 8 bridge feature sections.
- Separate power grip: 0.12 g, 2 m 55 s; 3 bridge feature sections.
- Center: blocked. Bambu CLI reports that nothing can be sliced because no object is fully inside the print volume. Four recorded attempts are in the JSON. The source mesh is 217.08 × 125 × 23 mm and its bbox dimensions are inside nominal A1 volume, so the failure remains unresolved.

Bambu emitted only the `not_support_traditional_timelapse` notices for successful slices. Supports were not generated. Bridge section counts are direct G-code feature tags; they count tagged segments, not unique spans, and do not certify bridge quality. Actual 3MF/G-code files were temporary and are reproducible through `replay-slices.sh`.

## Profile and mass assumptions

The installed Bambu PLA Basic A1 preset reports a density of zero. A derived profile copy sets `filament_density` to 1.24 g/cm³ so Bambu writes a usable mass value. The three profile copies and SHA-256 provenance are stored in `profiles/`. This is a stated planning density, not a measured material lot. `estimates.json` applies $20/kg to those slicer grams and separately gives process-based bench-handling time ranges. Cost excludes electricity, equipment, labor, and failed-print allowance. Time estimates are not observed assembly times.

## Source traceability and replay

Run `./replay-slices.sh /path/to/output-dir` with `gh`, `bambu-studio`, and an installed Bambu Studio datadir. It downloads the pinned `gallery-joined42` artifact from run `52038115222`, checks each model hash, and recreates the four successful 3MFs. It also writes a center attempt log; center is expected to fail until its in-bed placement is resolved. It does not modify the CAD source or submit anything to a printer.

The full pinned artifact manifest is [`native-gallery-manifest.json`](native-gallery-manifest.json). Original artifact source SHA is `e97e3485e274074e3a7dd338a504ae193193461f`; the archive manifest binds full-left, full-right, center, power-holder, and power-grip models with SHA-256 values. Each input mesh is treated unchanged for successful slices; ordinary Bambu bed placement is part of the slicer job.

Use [`inspection-checklist.md`](inspection-checklist.md) to record physical decisions. At the time of this evidence package, **no part has been physically printed or inspected**.
