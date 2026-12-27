# Porta John e97 manufacturing inspection checklist

**Lot / build ID:** ____________________  **Operator:** ____________________  **Date:** ____________________

**Decision fields:** `PASS` / `FAIL` / `HOLD` / `NOT DONE` — mark one per line and add measurements or photo IDs. Do not mark a physical item PASS from a slicer result.

| Gate | Decision | Record / acceptance evidence |
|---|---|---|
| Source traceability | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Confirm source `e97e3485e274074e3a7dd338a504ae193193461f`, CI run `52038115222`, artifact `gallery-joined42` / `17946968790`, and all five SHA-256 values. |
| Effective A1 profile | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Confirm Bambu Studio 02.09.02.65, A1 0.4 mm, 256 × 256 × 256 mm effective nominal volume, 0.20 mm Standard, two walls and 15% infill in both CLI settings export and each 3MF. Record installed filament and spool lot: ____________________. |
| Filament density and material | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Installed PLA Basic parent resolves to 1.26 g/cm³. Confirm actual material and spool lot before print; slicer grams/cost are estimates, not weighed spool consumption. |
| Bed placement / bounds | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | All five exact meshes sliced with the effective 256 × 256 mm plate and slicer-managed placement. Review each pose in the 3MF; record physical printer/plate and any placement adjustment: ____________________. |
| Supports and adhesion | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Supports are disabled and auto brim selected for every slice. Review first-layer footprint and edge-lift risk. Right, center and power holder have non-critical floating-region/cantilever warnings; decide whether to orient differently or enable supports before printing. |
| Bridges and floating features | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Review right 304, left 298, center 32, power holder 7 and power grip 1 Bridge feature sections, plus floating warnings. These are G-code tag counts and slicer warnings, not a bridge or strength pass. Record observed spans/defects after printing: ____________________. |
| Native mesh / shell inspection | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Inspect thin features, marker suppression, wall gaps, seam/rim damage and unintended cavities in preview and physical parts. Record findings: ____________________. |
| Right shell print | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Slicer evidence exists; physical status at report creation: NOT PRINTED. Record job ID, measured mass/time and defects: ____________________. |
| Left shell print | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Slicer evidence exists; physical status at report creation: NOT PRINTED. Record job ID, measured mass/time and defects: ____________________. |
| Center shell print | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Slicer evidence exists with the unchanged source mesh and full A1 profile. Physical status: NOT PRINTED. Record actual placement, job ID, measured mass/time and defects: ____________________. |
| Power holder and grip | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Separate slices exist. The installed positions in source provenance do not prove fit or retention. Record physical fit, handling and retention: ____________________. |
| Mechanical assembly / joinery | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Full joint, fasteners, inserts and covers are not integrated in these source models. Complete only against an approved assembly definition. |
| Harness and electrical bench | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | Conditional on integrated routing, controller, switches, power and final harness. Record continuity, short, power-on, firmware/key-scan and acceptance results: ____________________. |
| Physical fit / function | ☐ PASS ☐ FAIL ☐ HOLD ☐ NOT DONE | No physical part, fit, wire, electrical, service or load inspection has been performed for this evidence package. |

**Disposition:** ☐ Proceed to supervised prototype print  ☐ Rework slicer setup  ☐ Hold for CAD/hardware integration  ☐ Reject

**Inspector notes / measurements:**

________________________________________________________________________________

________________________________________________________________________________
