# Porta John e97 manufacturing inspection checklist

**Lot / build ID:** ____________________  **Operator:** ____________________  **Date:** ____________________

**Decision fields:** `PASS` / `FAIL` / `HOLD` / `NOT DONE` — mark one per line and add measured values or photo IDs. Do not mark a physical item PASS from a slicer result.

| Gate | Decision | Record / acceptance evidence |
|---|---|---|
| Source traceability | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Confirm `e97e3485e274074e3a7dd338a504ae193193461f`, CI run `52038115222`, artifact `gallery-joined42`, and model SHA-256 against `native-gallery-manifest.json`. |
| A1 profile | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Confirm Bambu Studio 02.09.02.65, A1 0.4 mm, 0.20 mm Standard, 2 walls, 20% infill. Record installed filament and actual spool lot: ____________________. |
| Density assumption | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Current slice uses 1.24 g/cm³ override because installed PLA Basic density is zero. Replace with measured/verified material density if needed; do not read the cost estimate as a measured spool mass. |
| Bed placement / bounds | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Confirm each part fully inside 256×256 mm nominal plate after placement. Record transform for center if GUI/manual placement resolves its CLI blocker: ____________________. |
| Supports and adhesion | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Side/holder/grip slices report support unused and auto brim. Inspect first-layer footprint and any edge lift risk in actual plate preview. |
| Bridges | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Inspect all Bambu Bridge feature sections on both shells and power parts; record unsupported spans, orientation, and likely sag/closure concerns: ____________________. Feature-section counts are in `slice-results.json`; counts are not a bridge-strength pass. |
| Native mesh warnings | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Check sliced model for omitted thin features, marker suppression, wall gaps, seam/rim damage, or unintended cavities. Record warnings/details: ____________________. |
| Shell print, right | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Physical status at report creation: NOT PRINTED. Record print ID, measured mass, print time, defects: ____________________. |
| Shell print, left | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Physical status at report creation: NOT PRINTED. Record print ID, measured mass, print time, defects: ____________________. |
| Center part | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Slice is BLOCKED in CLI with `Nothing to be sliced...no object is fully inside the print volume`. Do not represent as printable until a reviewed in-bed pose and successful slice are saved. |
| Power holder and grip | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Separate slices exist; installed position is source provenance only, not proof of fit/retention. Record actual fit and handling: ____________________. |
| Mechanical assembly / joinery | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Full joint/fasteners/covers are not integrated in these source models. Complete only against a separately approved assembly definition. |
| Physical fit / function | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | No physical part, fit, wire, electrical, service, or load inspection was performed for this package. |

**Disposition:** ☐ Proceed to supervised prototype print  ☐ Rework slice setup  ☐ Hold for CAD integration  ☐ Reject

**Inspector notes / measurements:**

________________________________________________________________________________

________________________________________________________________________________
