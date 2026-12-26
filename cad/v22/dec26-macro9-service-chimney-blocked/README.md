# Macro9 service station 6mm lower-owned chimney — BLOCKED at actual rear hatch

Isolated engineering exploration only; no printable coupon or full-case approval. No project geometry changed. Actual lower source tools from source checkpoint 861b7008f577309eba4aff4ec1907b684457767b; nine-cavity native slab source base 88043f6b2a4048cebbdfbab2e7b7a0cf70fe7db2, local Z0..18, world +11. Input native hashes in audit.

Replay one bounded job, CadQuery 2.7.0, NumPy/SciPy, original exact lower source and proofs and separate actual measured hardware:
```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -B -u build_coupon.py --source <lower-source> --lower <lower-output> --upper <row3-output> --hardware <measured-insert-output> --out out
```
Expected fail-closed exit nonzero, before any STL/STEP export. Label/export code never executed, not qualified. Lightweight exact missing-region classifier: `python -B classify_blocker.py <upper-row3-local.step>`; output in out/missing-region-diagnostic.json. No full CAD regen.

## Generic native checks passed, not actual feasibility
Same historical flat bearing seat Z2.45 and M4x8, Ø7.5 recess +.4 chamfer, Ø4.5 shaft, 2mm flush plate. Source 4mm insert span6.45–10.45, straight pilot end10.95. Trial 6mm insert6.45–12.45, straight end12.95, conical apex15.65; lower-owned chimney r5.15 rises to18.0 from seam11, upper matching open-bottom pocket r5.4 to18.5. Nominal .25 radial gap, 1.6mm minimum roof target. Isolated generic static mating/plate/screw and measured insert vs upper clear, positive lower/upper roof and insert wall witnesses zero missing, nine upper lift samples 0–12 clear. Source material below Z10.95 exactly unchanged. Expected measured-envelope melt overlap lower22.40932mm³, probable lead zero. Hypothetical M4x10 geometric-only clear (not approved); M4x12 collides roof2.71957mm³, never force. No temperature, stress, exact thread, slicer, physical proof.

Actual lower rear station anchor at (9,33.5) witness17.62970mm³ fully present, stationary pack/terminal/sled/power overlaps zero. Actual nine-key upper slab is a different result.

## Actual exact upper fail: existing rear-center wire exit
- Original conservative required stock **27.500396mm³ missing**.
- Proper envelope with 1.60 radial cylinder and 1.626 plane-normal roof (not reduced wall target) **21.607392mm³ missing**.
- Actual proposed clearance pocket intersects existing void **10.551796mm³**. Missing bbox x7.50–10.50, y28.10–30.6987, world z11–13.5490; guard missing reaches Z13.75. These coordinates match rear-row center key (9,19) V9a round wire exit source `wire_exit.py`: R1.5; bend radius2; local center Y8.28, Z−.75; max Y≈30.78 and Z13.75 world. The proposal invades wire exit; not outer-wall failure. Stop, no geometry release.
- Sufficient pure-Y avoidance with required r7.0 stock guard means y≥37.6987 at x9, but exterior y42 means center≤35 keeping complete guard. Sufficient pure-X avoidance calls for ≥8.5mm shift from x9; original narrow hatch ear16.5 width and service boss radius5.25 leaves only ±3mm wholly on ear. Diagonal/alternate not tested; would require explicit new hatch/routing design; never weaken roof guard.
- Recommendation: choose individually measured/qualified **4mm service inserts** for the existing five service stations using the same M4×8 screw; supplier dimensions, OD/length/lead/pilot/engagement and actual sacrificial print torque/retention must be checked before installation. No purchase made. The existing historical smaller rear station was deliberately relocated from Y31.5 to Y33.5 after a material failure, not verified physical hardware. Keep hidden four upper-owned 6mm trial separate, not yet started. Do not extend the 6mm insert across removable seam in original material.

Source-only checkpoint: two exact scripts and compact actual JSON evidence, no outputs or private photos.
