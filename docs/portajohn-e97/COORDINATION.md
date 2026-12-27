# Porta John 42 engineering coordination

The CAD, manufacturing, firmware, and presentation branches start from `e97e3485e274074e3a7dd338a504ae193193461f` in `WaylonWalker/zmk-config-42block`. Each stream keeps its changes and evidence in its own worktree. This coordination branch records the independent review and leaves integration pending.

## Base verification

| Check | Result |
| --- | --- |
| `python -m unittest discover -s tests -v` | 1 passed. All 42 matrix positions match the historical electrical transform and layout order. |
| `python cad/v22/dec26-catalog-render-runner/test_render_catalog.py -v` | 4 passed. Catalog admission checks cover path escape, missing or wrong fit evidence, and matching hash with wrong identity. |
| `cad/v22/native-gallery-ci/test_gallery.py` | 7 passed with Pillow 13.0.0, NumPy 2.3.5, and SciPy 1.17.0. The test process used Matplotlib 3.10.8's bundled DejaVu Sans when the fixed Debian font path was absent. Repository sources were unchanged. |
| `uv run --python 3.12 --no-project --with-requirements cad/v22/native-proof-ci/requirements.txt python -m unittest discover -s cad/v22/dec26-source-access-plugs-support -p test_source.py -v` | 2 passed with the repository's CadQuery/OCP environment. |
| `python cad/v22/dec26-native-assembly-renderer/test_gates.py` | The base checkout rejects split36 with `approved source missing: split-family-slim-v2/family-specs-split.json` before the test reaches its expected cap-height rejection. `cad/v22/dec26-slim-split/family-specs-split.json` matches the pinned bytes and SHA-256. The historical catalog expects its own staged artifact tree. |

## Initial CAD checkpoint

`coord/portajohn-e97-cad` at `44733b99ebf74674b81b62217f6b47785b125521` contains a source inventory and readiness report. An independent comparison verified all 19 SHA-256 values against the base and checked that the commit adds only its four private workstream files. This checkpoint includes neither a harness solid nor a calculated clearance. Its Python-runtime blocker is resolved by the successful CadQuery/OCP run above. The subsequent CAD pass uses Luna xhigh for the missing native assembly and interference proofs.

The feature remote advanced independently to `bf9752d` during dispatch. Its `dec26-porta42-detachable-harness-plan` proposes a 10-net pass-through and 12- and 14-position connectors, with up to three additional right-column contacts conditional on the source switch ownership. The plan was sent to CAD as an interface reference. Its geometry and assumptions require checks against the pinned assembly. Dot owns Mac corner, macro palm sculpt, joint and single-port geometry. Any shared-file integration requires coordination with Dot.

## Exact native CAD inputs

The exact-base [Native Porta John CAD proof run](https://github.com/WaylonWalker/zmk-config-42block/actions/runs/52038115222) succeeded. I downloaded each archive, verified its GitHub SHA-256, then replayed `verify_canonical_payload` against `e97e3485e274074e3a7dd338a504ae193193461f`. It verified 30 files across the three part manifests. The raw mesh auditor independently passed all five printable STLs.

| Artifact | ID | Archive SHA-256 | Mesh triangles |
| --- | --- | --- | --- |
| `native-proof-left` | `17946908771` | `31b12e2b216661a4c10ec4bd6b2dca51588ad40e396a122dc62c7f9d557f1a6e` | Left 775,898 |
| `native-proof-right` | `17947706859` | `a931843c8c3721d82b07ac33af9073858053fd78e69f2eed6885f6bf13863a7f` | Right 757,622 |
| `native-proof-center` | `17946933296` | `2c630f50022ea78610c1732dab641d4ed39ed94fadd444b92c9bda61b5051fd1` | Center 125,840, power holder 7,284, power grip 67,658 |

Both hand manifests report 21 completed native lower cuts, one valid reloaded solid and zero added or removed cap material in the lower-cut proof. The center manifest covers native crossover. The power holder and grip are separately modeled part candidates. I shared these artifact IDs with CAD, manufacturing, and presentation.

Independent CadQuery import of the three CI case STEP files found one valid solid per part. At the literal source poses `center.intersect(left)` and `center.intersect(right)` each returned 0 mm³. This checks static case volumes. Hardware, local seam gaps, mating motion, and shell tolerance are separate checks.

The base's [ZMK CI run](https://github.com/WaylonWalker/zmk-config-42block/actions/runs/52038115522) passed all eight existing artifact entries, including Porta John and Macro15 calibration. These were historical personal and calibration builds. Product-branch builds are tracked separately.

## Independent native center rebuild

The clean-source `center --scope full` build exited successfully with Python 3.12 and the pinned requirements. Its two directed BRep equivalence differences were 0 mm³. The final center, power holder and grip each passed raw topology. The holder and grip STL SHA-256 values matched CI. The center had the same 125,840 triangles and a signed-volume difference below 0.00000001 mm³. Two of 62,922 unique vertices had nonzero nearest-vertex distance in each direction, with a maximum of 0.02710 mm. Keep using the CI archive for comparisons that require identical triangulation bytes.

```sh
GITHUB_SHA=e97e3485e274074e3a7dd338a504ae193193461f OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  uv run --python 3.12 --no-project --with-requirements cad/v22/native-proof-ci/requirements.txt \
  python cad/v22/native-proof-ci/build_component.py center --scope full --output /tmp/portajohn-e97-center-replay
```

I also inspected the CI hand marker evidence for all 42 V9a sites. Each hand had 21 retained marker guards and zero recorded marker or seat overlap from the thumb-routing tool. The maximum relative lower-cut marker error was below `6.3e-15`.

## Presentation review

Presentation was pushed to [`coord/portajohn-e97-presentation`](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-presentation) at `88eb26271e5d487748ef890416ef3e04e222441f`. I verified exact base ancestry and a workstream-only diff. The workstream verifier passed. I independently matched the six STEP/STL byte counts and hashes to the verified CI archives, checked all three PNGs are 1280 × 960, parsed the wiring SVG, and inspected the center render. The presentation covers three separate case parts and the firmware-declared matrix. It carries no assembled geometry or physical harness validation.

## Manufacturing checkpoint review

I pushed and verified [`coord/portajohn-e97-manufacturing`](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-manufacturing) at `d6ffce0d694422d849c3f8ea2d05492d882cbef2`. Its evidence validator and shell syntax check passed. Its four G-code results, cost and handling estimates, and inspection checklist remain traceable to that run.

The center CLI rejected a 217.08 mm wide native part. Debug output reported an effective 200 × 200 × 256 mm build volume, and the exported project records `printable_area` as `["0x0", "200x0", "200x200", "0x200"]`. The installed A1 preset inherits its 256 mm square plate from `fdm_bbl_3dp_001_common.json`; the sparse preset load did not carry that into the project. I assigned a resolved-profile replay for all five parts. The earlier estimates use the fallback settings. [Bambu Lab A1 specifications](https://cdn1.bambulab.com/documentation/quick-start-a75adcb1d5d5e/Quick%20Start%20Guide%20for%20A1.pdf#page=22)

The independent area-only probe added the official parent `printable_area` to the initial machine JSON and used the same exact center STL, process, and filament preset. With `--arrange 1`, Bambu Studio exited 0, counted one printable instance in a 256 × 256 × 256 mm volume, and exported a valid 3MF. Its G-code had 31 bridge-tag sections, support disabled, 120.72 g filament and 14 h 12 m 07 s model time. This isolates the build-volume error. Use the full resolved-profile replay for manufacturing totals.

```sh
# Set mfg_profiles to the checkpoint's manufacturing/profiles directory.
# Set center_stl to the verified center-full-lower.stl.
parent=/opt/bambustudio-bin/resources/profiles/BBL/machine/fdm_bbl_3dp_001_common.json
jq --slurpfile parent "$parent" '.printable_area = $parent[0].printable_area' \
  "$mfg_profiles/a1-04-nozzle.json" > a1-area-probe.json
bambu-studio --datadir "$PWD/a1-probe-settings" \
  --load-settings "$PWD/a1-area-probe.json;$mfg_profiles/a1-020-standard.json" \
  --load-filaments "$mfg_profiles/pla-basic-a1-density-override.json" \
  --debug 4 --arrange 1 --slice 0 --export-3mf center-area-probe.3mf "$center_stl"
unzip -t center-area-probe.3mf
```

## Integration boundary

The base contains no tracked STEP, STL or 3MF files. Manufacturing and presentation must bind generated or recovered CAD bytes to their exact source and part scope. Independent native part proofs support part-level slicing and renders. An assembled view needs verified mating placements, and a detachable-harness claim needs actual source routing and service clearance. Keep build success, slicer output, digital clearance, and physical inspection separate in product status.

The primary checkout has untracked `justfile` and `post.md`. Integration, release and migration remain pending. The user authorized normal pushes to dedicated checkpoint branches. See the [handoff](../../HANDOFF.md) for branch and evidence commit IDs.
