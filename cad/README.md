# Porta John CAD

This CAD project lives beside the ZMK firmware. It keeps the ZMK matrix and visual layout as inputs and does not change the firmware overlay or keymap.

## Install the pinned CAD engine

The build scripts require Sculta 0.4.6. They reject other versions and always use strict geometry evaluation.

```sh
cargo install --git https://github.com/wrong-nebula/sculta \
  --rev "$(cat cad/SCULTA_REVISION)" --locked sculta-cli
```

Set `SCULTA_BIN` only when the pinned executable is not named `sculta` or is outside `PATH`.
For the independent STL audit, install the pinned Python geometry dependencies:

```sh
python -m pip install -r cad/keyboards/right/requirements-geometry.txt
# Optional: only needed to rebuild native profiles or compare them to supplied STEP files.
python -m pip install -r cad/keycaps/requirements-reference.txt
```

## Build and audit

```sh
./cad/build.sh --help
./cad/build.sh --version
./cad/build.sh audit layout
PYTHONPATH=cad/routing python3 cad/routing/route.py cad/routing/examples/porta-coupon.json --out cad/generated/routing-coupon
sculta eval --strict --unit mm cad/generated/routing-coupon/coupon.sculta
./cad/build.sh validate --name right-seats
./cad/build.sh validate --name standard-cap
./cad/build.sh validate --name saddle-cap
./cad/build.sh validate --name left-plate
./cad/build.sh validate --name right-plate
./cad/build.sh validate --name battery-door
# Optional local reference audit; STEP files are not tracked in Git.
python cad/scripts/compare-reference-profiles.py --kind caps --sections-dir cad/generated/step-section-comparisons --renders-dir cad/generated/native-cap-closeups
python cad/scripts/compare-reference-profiles.py --kind plates
python cad/scripts/compare-reference-profiles.py --kind battery-door
python cad/keycaps/tools/build_cap_layout.py --format glb --output cad/generated/glb/caps-only.glb
python cad/keycaps/tools/audit_cap_layout.py
python cad/scripts/build-development-review.py
python cad/keycaps/tools/build_cap_family_stl.py
python cad/keycaps/tools/build_cap_layout.py --format stl --output cad/generated/stl/caps-only-layout-42.stl
python cad/scripts/export-review-assembly-stl.py
python cad/scripts/build-artifact-index.py
./cad/build.sh right stages
./cad/build.sh right mesh
./cad/build.sh part --name right-seats --format glb --preview-size 2048
./cad/build.sh part --name right-seats --format stl
./cad/build.sh part --name right-seats --format step
./cad/build.sh preview --name right-seats --size 4096 --view iso
./cad/build.sh part --name standard-cap --format step
./cad/build.sh part --name saddle-cap --format glb --preview-size 2048
./cad/build.sh part --name left-plate --format glb
./cad/build.sh part --name right-plate --format step
./cad/build.sh part --name battery-door --format glb
./cad/build.sh part --name mx-native-cutter --format stl --output cad/keyboards/right/generated/mx-native-cutter.stl
./cad/keyboards/right/tools/compare-mx-cutter-sections.py
./cad/build.sh assembly --caps --view assembled --format glb
./cad/build.sh assembly --caps --view exploded --format glb
./cad/build.sh assembly --caps --view underside --format glb
./cad/build.sh assembly --uncapped --view exploded-underside --format step
```

Generated files go under `cad/generated/` or the right-housing build directory and are ignored by Git. `part` supports GLB, STL, and STEP output. `preview` supports 2048- and 4096-pixel renders. `right stages` evaluates the 21 seat cuts in strict mode and checks the stage logs. No command disables strict mode.

The layout audit checks 42 unique firmware positions, 21 positions per hand, the 36/6 cap assignment, 84 terminal IDs, 16 logical nets, the preserved geometry copies, and the ZMK visual layout. It warns that A/B terminal roles and the 15 mm cap height datum remain unverified.

`audit_cap_layout.py` compares all cap placements with the firmware geometry. It writes JSON and Markdown reports. The audit lists saddle key IDs and reports missing, duplicate, orphan, or mismatched placements.

The routing command above is a synthetic four-key coupon with surrogate obstacles. It reports the nominal and miter-aware 0.4 mm wall bounds and emits a Sculta body for strict validation. It is not the recovered 16-net keyboard route; final trace continuity and trace walls remain unaudited.

## Current geometry state

The right housing is an experimental native model. Its 21 strict switch-seat cuts pass. The final mesh has one watertight component. The original MX cutter comparison reaches 2.80 mm at the thumb-seat web. The housing exterior, 0.4 mm wall, switch fit, and print status remain open.

The left keywell passes strict evaluation as one named watertight part; independent analysis of CI run 49409896120 found 22 connected components. It is not a verified printable solid. It is only a partial keywell. The sectioned body fails because one `extrude2d` profile has 88 holes. Sculta allows at most 32 holes. A split-profile diagnostic later fails at `add(_left_body_s1_23)` because a tool shifts by 0.0003729020854 mm. `cad/STATUS.json` records both failures. The complete left housing and palm rest need a feature-based native reconstruction.

The native center return candidate passes strict geometry validation. Electrical continuity and the 0.4 mm trace-wall minimum remain unaudited.

The standard and saddle caps now use native lofts and curved subtraction tools. Their MX stem bosses and cross sockets remain in the native models. Strict geometry passes, and the smoothness check finds no stacked profile extrusions. Both caps remain `REVIEW_REQUIRED`. The standard cap has a 1.206 mm maximum symmetric surface distance and a 3.53% B-rep volume delta. The saddle cap has a 1.052 mm maximum distance and a 1.53% volume delta. Their non-sharp normal p95 values are 6.97° and 6.77°. The acceptance limit is 5°. See `cad/keycaps/reports/cap-surface-comparison.json` and the generated STEP section overlays before any completion claim.

The left and right plates and battery door pass strict geometry and dimensional checks. They fail the surface smoothness and normal-continuity checks because their sources still use stacked profile extrusions. The door also lacks a verified installed transform. See the comparison reports in `cad/accessories/reports/`. Use `rebuild-step-profiles.py --allow-faceted-review` only to create a diagnostic candidate. This flag does not make a model acceptable.

`python cad/scripts/compare-reference-profiles.py --kind caps --sections-dir cad/generated/step-section-comparisons --renders-dir cad/generated/native-cap-closeups` creates high-resolution close-ups and section overlays when the local STEP references are present. The reports keep strict geometry, dimensional accuracy, surface smoothness, normal continuity, and physical fit as separate results.

`python cad/keycaps/tools/build_cap_layout.py` creates a strict 42-instance cap GLB from firmware geometry. It hides the two source prototypes from the scene. The independent audit reports 36 standard and 6 saddle caps. All six thumb keys are saddle caps. The 15 mm cap height remains provisional.

The `assembly` command is gated. It exits with status 4 and lists missing inputs from `cad/STATUS.json`. The full keyboard remains blocked by the incomplete left housing, the unplaced battery door, and unverified hardware mounts.

`cad/STATUS.json` keeps reference source, native source, strict result, dimensional accuracy, surface quality, and physical fit in separate fields. FeatureScript files are tracked. STEP files are local and ignored. Local STEP comparisons need the original files at the documented paths.

## Directory map

- `keyboards/` holds the 42-key geometry, right-seat model, and center/left candidates.
- `keycaps/` holds native cap profiles and cap placement data.
- `hardware/` holds provisional controller, socket, switch, and button models.
- `accessories/` holds native plates, tools, and covers.
- `routing/` holds the router, firmware netlist evidence, and trace recovery experiments.
- `reference/` holds tracked FeatureScript and historical audit records. STEP references are supplied locally and ignored by Git.
- `tests/` holds CAD layout and routing checks; the ZMK layout test remains under root `tests/`.
- `scripts/` holds the CLI, layout audit, and geometry utilities.
- `tools/` is the home for future CAD tools shared across component groups.

## CAD CI

`.github/workflows/cad.yml` runs separately from the existing ZMK workflow. It installs the pinned Sculta revision, checks the layout and router data, strictly validates native components, exports GLB and STL review files, renders previews, and verifies that the full assembly gate reports its missing native inputs.

Each CAD workflow run uploads two downloadable artifacts for 30 days:

- `porta-john-cad-review-<run>-<attempt>` contains thumbnails, 2048/4096 renders, partial assembly GLBs and STLs, the 42-position cap GLB and STL, component GLBs and STLs, placement and strict geometry audits, dimensional and surface-quality reports, and the artifact index.
- `porta-john-layout-<run>-<attempt>` contains layout and ZMK visual audit reports.

Open the **CAD validation** workflow run on GitHub and download its artifact from the run summary. Generated binaries stay under ignored `cad/generated/`; they are not committed to Git. The artifact does not contain STEP files.

The stable review paths are `cad/generated/thumbnails/`, `highres/`, `glb/`, `stl/`, and `reports/`. `cad/generated/artifact-index.json` lists each file, view, size, and purpose.

The review assembly is partial. It contains the left keywell, center returns, right housing candidate, underside plates, and 42 cap instances. It has no STEP reference solids. The exploded view shows the unplaced battery-door candidate at a display offset. Top and iso renders use 2048 and 4096 pixels. Custom-camera underside renders use 2048 pixels.

The artifact includes assembled and exploded partial-scene STLs, a 42-position cap-layout STL, a cap-family STL with one copy of each cap, separate standard and saddle cap STLs, both plate STLs, and component STLs. These review scenes do not represent the complete keyboard. STEP comparisons need local reference files and do not appear in GitHub artifacts.

See [CAD quality contract](QUALITY.md) for the distinction between strict evaluation, printable topology, smooth feature-based CAD and verified physical fit.

## Open hardware license

Original TickleMyKeys hardware designs are licensed under [CERN-OHL-S-2.0](../LICENSES/CERN-OHL-S-2.0.txt). Read the [license scope and third-party exclusions](LICENSE.md) before distributing designs or products. Commercial use is allowed under the license terms; engineering candidates remain non-production until qualified.
