# CAD escalation handoff

**Implementation/evidence commits:** `9ad904be4d362310a47acfec010d46f659bca747` (`Add native full-42 detachable harness fit screen`) and `ea3f73fdf8921a37eec1dea7c1691b8c5382c93d` (`Include installed center power parts in harness screen`). These payload SHAs precede this handoff status record, so the evidence reference does not depend on its own commit SHA.

**Branch/base:** `coord/portajohn-e97-cad-native` at exact base `e97e3485e274074e3a7dd338a504ae193193461f`. The work is in the task's T3-provisioned checkout and only under `cad/v22/coord-e97-harness-native/`.

## Completed evidence

- Downloaded exact `native-proof-left`, `native-proof-right`, and `native-proof-center` outputs from successful GitHub Actions run `52038115222` at the exact `e97e348` source commit. Artifact IDs: left `17946908771`, right `17947706859`, center `17946933296`.
- Rechecked each native STEP and STL SHA-256 against the matching full-scope build metadata. Rechecked the three raw-mesh report hashes and required each `topology_pass` to be true. The 42-key input proofs state 21 lower keys per hand.
- Rechecked the installed center power holder/grip STL and raw-mesh proof hashes and included both as separate obstacle meshes. Their full source-native triangle bounds are in the report.
- Ran `native_screen.py` over the exact native STL facets. It screened 12-way/14-way connector envelopes at 19 elevations, candidate passive carriers and strain reliefs, 10- and 13-wire guards, 0–25 mm plug withdrawal poses, and a bounded front-joint M4 driver approach envelope.
- Source-native unit check passed: `uv run --python 3.12 --no-project --with-requirements cad/v22/native-proof-ci/requirements.txt python -m unittest discover -s cad/v22/dec26-source-access-plugs-support -p test_source.py -v` (2 tests).
- CAD fixture screen passed as a computation and wrote `native-screen-report.json`; its geometric results are negative for the proposed interface, documented below.
- `sha256sum -c cad/v22/coord-e97-harness-native/input-artifact-hashes.sha256` passed for all 12 downloaded native STEP/STL files.

## Exact geometric findings

- The proposed anchor pair at `(x=±30, y=−34) mm` has no tested vertical fit. The JST 12-way left and 14-way right envelope each collide with native center stock at all 19 tested elevations (board base `z=0.8..15.2 mm`; envelope `7.15 × 18.25/20.75 × 5.7 mm`, above a 1.6 mm assumed carrier).
- The assumed 26.75 × 12 × 1.6 mm passive carrier and keeper/strain-relief blocks collide with center stock at all five low placements.
- All 10 left-side and 13 conditional right-side 1.0 mm OD, 1.25 mm pitch straight wire guards from the connector mouth to the nominal seam collide with source stock. The route needs a new native channel/portal or different coordinates.
- The plug housing envelope collides at the mated pose, so its 5 mm release-screen motion and 25 mm seam withdrawal path fail before service movement begins.
- A 3 mm M4 hex-blade bounding envelope and separate 6 mm tool-barrel envelope from the prospective front-joint datums `(±57.277, −42.5, z=12.5..23 mm)` intersect both the center and corresponding side native meshes. This base does not include an installed screw/insert or exact driver model; it shows no clear approach through the current source stock at those datums.

## Limits and next work

- The JST manufacturer PDF gives external dimensions and 1.25 mm pitch. The vendor STEP ZIP endpoint returned HTTP 403, so the CAD check uses conservative drawing envelopes, not imported part geometry. There are no contact, solder-tail, latch, strain-force, or actual driver-shape claims.
- Exact ownership of center-crossing switch/socket/diode parts, real positive terminals, clone-controller identity, and measured service cable slack remain unknown. The 12/14 pin map is a candidate logical mapping from the committed overlay only.
- To continue, choose a different actual bay or make a separately owned center-case successor with an explicit pocket and pass-through, then rerun the full mesh/BRep obstacles, real vendor model, passive carrier, keeper, wire paths, and M4 driver access. Preserve V9a, the printed angled coupon, and all Dot-owned source/shared paths.
- No source case or shared CAD path was edited in this checkpoint. Native STEP/STL binaries are local under ignored `input-artifacts/`; the committed manifest carries artifact IDs and hashes for reproduction.
