# Mac78 source recovery

Compared with recovery base `7943b6cb7523f977fca008e6e2e74c3a9dc71219`, also the observed remote tip of `feat/portajohn-v22-native`. The base has no Mac78 source tree. All nine Python modules in the archive's `swarm/negative-refinement/v9-final-checkpoint/` are byte-identical to their counterparts in `cad/v22/dec25-swarm/switch-negative-v9a/`. The archive's `swarm/standard-cap-poles/standard_shell_v22_transverse.py` is byte-identical to the transverse cap source in `cad/v22/dec25-followup/standard-cap-transverse/`. Those comparisons establish source lineage. The generated STEP negative and cap exports were not compared for geometric equivalence.

The private `Mac78-native-source-milestone.zip` has SHA-256 `fe471eba9dbd37b954320a20a2ef9344cae372ee436604a527bae5ebd89dfcf3`. The archive and generated SHA-256 manifests stay outside Git. The separate local review samples ZIP was unavailable in the supplied project and download locations.

## Verified scope

- Regenerated the editable layout from `layout.py` and matched the archived `layout.json` in full. The six rows contain 14, 14, 14, 13, 13 and 10 unique centers at 19.05 mm pitch. The layout envelope is 318.8 × 128.3 mm and uses a 7 mm margin and a downward row coordinate. The case guard records use Y = layout depth minus layout Y. A scratch edit to 19.15 mm changed the generated centers and envelope as expected.
- Reconciled the four archived stabilizer station records and their seven STEP tools per station with the editable layout. Delete, Return and left Shift use nominal 23.8 mm receiver spacing. Space uses 100 mm. The archived audit shows zero own marker and seam intersections and empty neighbor conflict lists. It also records about 1.74 mm³ of material overlap per side housing against the broad own clip-land guard on each of the three short stabilized keys. The archive describes this as peripheral land loss. The local check does not rerun these placed-tool intersections or qualify the critical lip.
- Rebuilt isolated 2u and 6.25u stabilizer plates, one 2.25u wide modifier and one 2u solid V9a coupon. Each was checked as a positive-volume single native solid, round-tripped through STEP with relative volume tolerance 1e-6, and passed the source raw STL topology and winding audit. The solid coupon retained the Ø0.05 mm marker at 0.0009817477042468 mm³. Mesh self-intersection, purchased stabilizer dimensions, retention and physical print fit remain unverified. The selected saddle spacebar and other modifier exports are archived evidence only.

## Reproduce

Use the private archive extraction with its sibling `swarm/` directories intact. The verified environment was Python 3.12.13, CadQuery 2.7.0, OCP 7.8.1.1, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. The verifier runs the supplied layout and coupon source in scratch and leaves the input files intact. Run from the repository root with a fresh output path under the private role directory.

```sh
mission="${MISSION_ROOT:?set MISSION_ROOT to the local mission directory}"
private="$mission/artifacts/07"
MPLCONFIGDIR="$private/mpl" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  "$mission/venv-proof/bin/python" -B cad/v22/overnight-mac78/verify.py \
  "$private/source" "$private/recheck" --coupons
```

Omit `--coupons` for layout regeneration and guard-record checks alone. Run `python -B cad/v22/overnight-mac78/test_verify.py "$private/source"` to check the accepted layout and rejection of a missing key, shifted center and incorrect stabilizer flag.

## Full-body source dependencies

- Historical `native_proof.py` describes 78 upper locator openings and three full switch cuts. Its literal sibling dependency `negative-refinement/v9a-checkpoint` is absent. The later case preflight instead imports the generated `v9-final-checkpoint/negative-0.05.step` and uses the matching editable seat source. The solid coupon independently calls the editable native negative builder from that checkpoint.
- `populate_protective_body.py` requires per-hand generated blank and mask STEP files in `case-native/protective-assembly/`. Its optional transfer path needs historical population progress and a prior STEP checkpoint. Population folders are absent from the archive. `finish_protective_full.py` requires a valid current full-key body and 78 marker records per hand before applying the archived stabilizer, mount, service and soft-profile tools. The layout envelope alone does not establish fit of the later protective body or its covers on a printer.
- The service snapshots describe the direct-controller baseline. The removable nRF adapter also requires a reviewed source manifest and its corresponding native STEP parts. That successor and the full 78-cut body were not built in this recovery.
