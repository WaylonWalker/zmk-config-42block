# Porta John v22: native negative recovery checkpoint
Status: experimental, not accepted for real housing or printing. This branch contains source and checkpoint reports, not generated solids.

## Rebuild and evidence
Python/CadQuery/OpenCascade only for generation. Original STEP never imported by the generators. Independent audit tools import original geometry exclusively to compare. Dependencies: CadQuery/OCP, NumPy, VTK, SciPy, Matplotlib.
 
- `seat-tool/seat_upper.py`: dimensioned rounded-square sketches, true straight extrusions, ruled tapered shoulder. Original tested upper scope has exactly zero missing/extra Boolean volume; 40 faces. Independent reviewer reproduced six edits and valid changed geometry. 
- `case_seat_proof.py`: takes arbitrary layout keys and XYZ/yaw/hand reflection; repeatedly cuts native solid. Uses a test rectangular blank, not original housing. Independent reviewer re-ran 21 per hand, all 42 valid cuts, each 1514.395 mm³ removed. The exact layout input is available as `cad/routing/examples/porta-layout.json` in the existing GitHub Sculta branch (not copied into this package).
- `pin_tools.py`: native four reliefs independently contained in original; center annulus still has 6.027 mm³ extra before applying retaining-slot core.
- `wire_exit.py`: native circular sweep with exact 2 mm bend, 3 mm diameter. Exposed-region test zero extra/missing; full standalone sweep extends 13.017 mm³ beyond original at internal termination. Final socket-core subtraction is needed.
- `socket_base.py`: native tangent line/R5 arc sketch, orthogonal intersection and corner fillets. Negative-Y isolated volume agrees within ~0.04 mm³; Boolean subtraction below kernel resolution, no claim of exact whole tool.
- `socket_profile.py`: original Sketch 5 dimensions, editable 2D offset wall, filleted vertices, central retaining slot. V2 uses sequential face fillets; v1 separately archived.
- `assemble_negative_experiment.py`: full native candidate (v2). Rail web/transition fillets and central/pin relief junctions still incomplete. No copied geometry. Valid single B-rep.
 
## Results: full candidate v2
Original CAD volume ~9999.82 mm³; candidate ~9993.65 mm³. Full default volume difference alone is misleading. Independent 0.05 mm occupancy grid: 9.29 mm³ missing and 3.17 extra, symmetric difference 0.125%; lower Z<3.35 only: 9.09 missing, 2.13 extra, 1.06% symmetric difference (v1 1.63%). Whole-tool worst sampled deviation 0.749 mm, localized rail/web. Whole-tool p95 ~0.002 mm, heavily influenced by large exact upper stages. V1 lower surfaces worst sampled error ~0.797 mm; v2 lower-only sampling pending. Do not accept the entire tool from global p95. Full-model OCP Boolean difference previously returned nonsensical near-original volumes for coincident boundaries; it is retained as failed diagnostic, not evidence. Exact upper scoped Boolean check is independently reproduced.
 
No strict Sculta check or physical fit. Native candidate's tessellated shape has zero observed boundary/nonmanifold/zero-area faces in VTK diagnostic; no full strict certificate. Actual housing application and wiring pending. Tool remains an experimental review candidate.
 
## Reproduction
From seat-tool with local original `key-tool-hot-swap.step` provided separately:
```
python seat_upper.py seat-upper-v22.step
python seat_upper.py seat-upper-wider.step --switch-width 14.7 --clip-width 14.2
python audit_upper.py
python case_seat_proof.py /path/to/porta-layout.json --hand right --out right-21-seat-proof
python wire_exit.py wire-exit.step
python wire_exit.py wire-exit-variant.step --radius 1.6
python audit_wire.py
python pin_tools.py pin-features
python pin_audit.py
python socket_base.py socket-base.step
python audit_base.py
python assemble_negative_experiment.py native-negative-v2.step
python audit_full_v2.py
```
No original STEP files in this bundle. The section overlay and lower-only report correspond to v1, labeled experimental; v2 quantitative metrics saved separately.
