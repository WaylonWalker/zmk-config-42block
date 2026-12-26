# Porta John v22: native CAD recovery
This isolated recovery adds a Python/CadQuery/OpenCascade feature-based path beside the existing Sculta 0.4.6 project. It does not replace the old CAD CLI, firmware, existing CI, reference FeatureScript or layout files. Status: **experimental review only**, not print-certified.
 
- [Standard cap](experiments/README.md): native 2 mm shell and internal fillet; worst sampled error 0.056 mm. Normal continuity and strict Sculta gates remain outstanding. Saddle not requalified.
- [Switch negative](seat-tool/README.md): dimensioned upper seat, pin tools, socket-retainer core, drafted base, wire sweep and rail. Upper seat exactly matches the scoped original in independent Boolean tests. Full candidate v2 is one valid solid; lower 0.05 mm voxel mismatch 1.06%, local rail/web error up to 0.749 mm.
- [Provenance review](experiments/CAD-PROVENANCE-ROAST.md): distinguishes editability, direct imported geometry, fidelity and manufacturing readiness.
 
Install the tested dependency versions in a separate Python environment:
 
```sh
python -m pip install -r cad/v22/requirements.txt
cd cad/v22/seat-tool
python seat_upper.py seat-upper-v22.step
python assemble_negative_experiment.py native-negative-v2.step
python case_seat_proof.py ../../routing/examples/porta-layout.json --hand right --out right-21-seat-proof
```
 
Generated STEP, STL, images and original STEP references are intentionally not tracked. See component READMEs for full reproduction and reference comparison commands. Existing audit JSON files are historical checkpoints, not proof that future runs pass. The next work is refining the rail/web blends, validating a full native cutter, then applying it to an actual shaped housing and checking physical wiring.
