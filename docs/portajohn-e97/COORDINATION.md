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

## Fully resolved A1 center replay

Bambu's CLI requires complete machine, process, and filament configs when using the profile-load flags. I exported the installed A1 0.4 mm, 0.20 mm Standard, and Bambu PLA Basic presets by resolving their parent chains, including the five machine G-code templates. I loaded those three JSON files into a clean CLI settings directory and arranged the source center STL with SHA-256 `e3c888a8cf599c4e5f18890fdc84eea06ca07129fe547712bc099ecc72bf0bf8`. The 3MF records only a placement translation of `(128, 113.50001, 0)` mm. [Bambu Studio CLI documentation](https://github.com/bambulab/BambuStudio/wiki/Command-Line-Usage)

The 3MF passed ZIP integrity. Its project settings and a separate CLI settings export both report `printable_area` as `["0x0", "256x0", "256x256", "0x256"]`, 256 mm height, 0.4 mm nozzle, 0.20 mm layers, two walls, 15% infill, support off, and stock filament density 1.26 g/cm³. The center toolpath reports 106.23 g, 2 h 05 m 56 s model time, 2 h 12 m 12 s total estimated time and 34 `Bridge` tags. Physical print and bridge inspection remain pending.

| Export | SHA-256 |
| --- | --- |
| `machine.json` | `979728a9293a4d1d163293a1a3efeca88ea73e675db172d2b6415895bf9a109b` |
| `process.json` | `130263da7adb24bff71f97acab9e7fd224d1ed7db0ff27728b9fd16cf00a0dc4` |
| `filament.json` | `9593bed7a08d231142d68f00295dd3f5b1dd9bf1bfe9d17d78a68c83894b0ccd` |
| `center-effective.json` | `018136eca8e6bb559d0b2cd615df22c12b6d4e47c501526df26d492f52101d49` |

Run from the resolved-profile directory, with `center_stl` pointing to the verified source mesh.

```sh
bambu-studio --datadir "$PWD/slice-settings" \
  --load-settings "$PWD/machine.json;$PWD/process.json" --load-filaments "$PWD/filament.json" \
  --debug 4 --arrange 1 --slice 0 --export-3mf "$PWD/center-full-a1.3mf" "$center_stl"
bambu-studio --datadir "$PWD/export-settings" \
  --export-settings "$PWD/center-effective.json" "$PWD/center-full-a1.3mf"
unzip -t center-full-a1.3mf
```

## Firmware review

The firmware stream built all five ZMK targets against its pinned official toolchain. I independently re-ran the matrix check, the generated DTS verifier, and the existing layout test. All five UF2 hashes matched the archived results. The only review change removed a trailing blank line in the runner and passed `git diff --check`; it was fast-forwarded to the firmware branch at `1b69db44ba9603d98bf8cdf840e930aa05da8228`. All product files were added in separate paths, preserving the original personal config and workflow. Simulator and hardware validation remain open. [Firmware build evidence](https://github.com/WaylonWalker/zmk-config-42block/blob/coord/portajohn-e97-firmware/docs/portajohn-e97/firmware/RESULTS.md)

## Independent CAD harness placement review

I verified the published [CAD screen](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-cad-native) and reproduced all 66 fixture records with the pinned CI meshes. At the proposed anchors `x=±30, y=−34 mm`, both JST GH envelopes intersect uncut center stock at all 19 elevations. Every jacket envelope in the 10- and 13-conductor tests hits stock, and both plug screens hit stock at 0 mm travel. The check includes the installed power holder and grip as separate obstacles.

I also reproduced the collisions as positive volumes using exact CAD booleans on the CI STEP bodies at sample board-base `z=1.6 mm`. The left 18.25 mm-wide and right 20.75 mm-wide housing guards overlap 743.778750 mm³ and 845.666250 mm³ of stock respectively. Each carrier guard overlaps 513.600000 mm³. At each front-joint datum the bounding hex-driver guard overlaps 60.831706 mm³ of side stock and 60.778756 mm³ of center stock. These are intersections with specific drawing and tool guards. A physical latch, exact driver, socket ownership and positive wire terminals still require inputs. The supplier download returned HTTP 403. [JST GH connector drawing](https://www.jst-mfg.com/product/pdf/eng/eGH.pdf)

The review changed only one README sentence to clarify the two actual housing widths. I assigned an isolated CadQuery workstream to model and test a harness-owned pocket, carrier, and service path over these native bodies while protecting the V9a, coupon, joint, and other shared geometry.

## Final A1 manufacturing replay

I independently ran both evidence validators on the published five-part replay at `4adf4c307efb7247478597a64a60f88f209fa944`. All five 3MFs passed integrity, source hash, effective settings, and G-code checks. The 256 mm A1 profile run reports 347.80 g, 9 h 30 m 16 s model time, 9 h 31 m 51 s estimated total and $6.96 at $20/kg. The right shell, center and power holder have floating-region or cantilever warnings with supports disabled. The handling and assembly ranges are estimates. [Manufacturing handoff and inspection checklist](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-manufacturing-a1/docs/portajohn-e97/manufacturing)

## TickleMyKeys review package

[The film and project archive branch](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-ticklemykeys/ticklemykeys) at `1cfe88d06419deace8db3d26853e5f59a5059b6f` contains 323 source files with matching SHA-256 checksums, plus the checksum manifest and handoff. I checked all 12 MP4s for video format and absence of audio, matched all three film case meshes to the exact `e97e3485` CI STL bytes, and rebuilt the exploded Blender scene from the imported files. Start with the [handoff for Dot](https://github.com/WaylonWalker/zmk-config-42block/blob/coord/portajohn-e97-ticklemykeys/ticklemykeys/HANDOFF.md) and its native-asset request. The recorded clips remain engineering previews. The package keeps the main project code and the local source archive in their existing locations.

## Pilot continuation review

The branch cut for this phase is `4821dda096f33234358239411772a2977247a411`. Dot’s canonical `a242a0cdf61f07d3b69b580426f8b16c69a7cf43` stays separate. The existing firmware builds and corrected A1 slicing results were reused.

The support work reused the original three 3MFs and mapped Bambu `Z_HEIGHT` comments and actual extrusion moves to native source coordinates. The right shell and center have floating-shell features from layer 5 (Z1.00 mm). The power holder has overhang features from layer 2 (Z0.40 mm) and first bridges at layer 4 (Z0.80 mm). Case X180 trials kept support disabled and failed to improve the overall warning evidence. The holder X90 pose reduced bridge tags from 7 to 1 and overhang tags from 20 to 1. The right candidate retains the object-level floating-regions warning. None of the trials changed native shape. [Layer and pose evidence](https://github.com/WaylonWalker/zmk-config-42block/blob/coord/portajohn-e97-a1-support/docs/portajohn-e97/a1-support/HANDOFF.md)

The CAD review independently intersected each Ø1 mm vertical jacket guard at `x=±18.5` and `z=0..5 mm` with the owner-measured EEMB LP653042 native `pack`, `clearance`, `terminal_guard` and `plug_guard_service` placed by the existing `measured_eemb.py` world transform. All ten left and thirteen right stubs intersect the pack by 2.866703 mm³ each. The [exact intersection ledger](cad-review/battery-interference.json) pins the source audit and battery generator hashes. No installed hardware or physical service pass is implied. Moving the ingress clear of the battery still requires stock, latch, driver, cover and strain-slack verification and a measured positive terminal map.

A coarse finite mesh grid then tested 353 left and 341 right battery-AABB-clear portal positions. Exact OCC confirmed the shared Y=25 mm solution at X=±24 mm using 1 mm × 12.25 mm (left) and 1 mm × 16.0 mm (right) vertical jacket guards from Z−0.1 to 5.0 mm. Each has zero intersection with native center stock, the owner-measured pouch and its clearance, terminal and detached plug-service guards. The closest native case distances are 1.414214 mm (left) and 0.500000 mm (right). Each has 1.35 mm to the battery clearance guard and 1.75 mm to the pack. The grid and exact result are retained locally in this branch, along with the reproduced OCC command. [Mesh grid](cad-review/portal-grid.json) · [Exact solid checks](cad-review/portal-occ.json) · [Replay script](cad-review/verify_portals.py)

```sh
uv run --python 3.12 --no-project --with-requirements cad/v22/native-proof-ci/requirements.txt \
  python docs/portajohn-e97/cad-review/verify_portals.py /path/to/pinned-center.step
```

The repositioned portal work is limited to its tested vertical span and uses the exact unchanged center. Both bays still need a complete tested assembly with defined retaining hardware, physical connector latch and lead bend/slack, real terminal ownership, measured driver motion and cover/desk constraints.

## CAD service checkpoint review

The [pushed CAD service candidate](https://github.com/WaylonWalker/zmk-config-42block/blob/8426ab8e88f9852efbe124b22e3fb32bf371ab1a/cad/v22/coord-e97-harness-service/HANDOFF.md) incorporates the replacement underside portals. I reran all eight focused tests, matched the five source-mesh inputs to the independently verified e97 archives, and opened each of the four carrier/keeper STEP models as one valid CadQuery solid. The V9a tree hashes match. The changes add separate carrier/keeper solids and leave the case and printed joint interfaces at their original native geometry.

The native audit confirms 10/13 jacket sweeps at 15.6874 mm apiece up to Z=5 mm, R3 bends and 0.25 mm adjacent-jacket clearance. The design passes the drawing-envelope 5 mm release and 25 mm withdrawal checks, and the owner-measured battery guards clear. The full sweep has no modeled service slack. Actual vendor latch, tail geometry and board footprint, physical terminal ownership, mounting hardware, battery/cover/desk clearance, and the blocked front M4 approach still gate a usable pilot. The earlier portal and keeper failures are preserved on the CAD branch. The [pilot checklist](https://github.com/WaylonWalker/zmk-config-42block/blob/coord/portajohn-e97-pilot/docs/portajohn-e97/pilot/HANDOFF.md) now records which dimensions to measure before ordering production hardware or finalizing wire cuts.

## Integration boundary

The base contains no tracked STEP, STL or 3MF files. Manufacturing and presentation must bind generated or recovered CAD bytes to their exact source and part scope. Independent native part proofs support part-level slicing and renders. An assembled view needs verified mating placements, and a detachable-harness claim needs actual source routing and service clearance. Keep build success, slicer output, digital clearance, and physical inspection separate in product status.

The primary checkout has untracked `justfile` and `post.md`. Integration, release and migration remain pending. The user authorized normal pushes to dedicated checkpoint branches. See the [handoff](../../HANDOFF.md) for branch and evidence commit IDs.
