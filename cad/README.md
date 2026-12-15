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
python cad/scripts/compare-reference-profiles.py --kind caps
python cad/scripts/compare-reference-profiles.py --kind plates
python cad/scripts/compare-reference-profiles.py --kind battery-door
python cad/keycaps/tools/build_cap_layout.py --format glb --preview-size 2048 --view iso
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

The routing command above is a synthetic four-key coupon with surrogate obstacles. It reports the nominal and miter-aware 0.4 mm wall bounds and emits a Sculta body for strict validation. It is not the recovered 16-net keyboard route; final trace continuity and trace walls remain unaudited.

## Current geometry state

The right housing is an experimental native model. Its 21 strict switch-seat cuts pass, and the post-cut bridges produce one watertight mesh component. The original MX cutter comparison still reaches 2.80 mm maximum boundary distance at the thumb-seat web. The housing exterior, 0.4 mm global wall requirement, physical switch fit, and printable status are not certified.

The left keywell passes strict validation as one watertight part, but it is only a partial keywell. The sectioned body candidate fails at line 338 because Sculta allows at most 32 holes in one `extrude2d` call and that profile has 88. A diagnostic split into 30-hole exact-coordinate chunks clears that limit, then strict validation rejects a later union at `add(_left_body_s1_23)` for a shifted tool of 0.0003729020854 mm. Both failures are recorded in `cad/STATUS.json`; the required fix is a feature-faithful shell reconstruction. Neither candidate is a complete, fit-validated left housing with palm rest.

The native center return candidate passes strict geometry checks as one watertight part. Its electrical continuity and 0.4 mm trace-wall minimum remain unaudited. Native standard and saddle cap candidates pass strict geometry checks. Their maximum symmetric vertex-to-surface distance is 0.115 mm against 0.03 mm STEP tessellations; volume differences are below 0.16%. Native left and right plate candidates pass strict validation and compare within 0.165 mm maximum symmetric surface distance; volume deltas are below 0.007% against 0.03 mm STEP tessellations. The battery-door candidate passes strict validation with 0.099 mm maximum surface distance and -0.0148% volume delta against a 0.03 mm STEP tessellation. Cap reference tessellations are not watertight; plate and battery-door reference meshes are watertight. Cap-to-switch fit, plate-to-housing fit, and the battery door's installed transform and clearance are not tested. The controller mount, routed net continuity, and final trace-wall audit remain open.

Native caps, underside plates, and a battery-door candidate are generated as Sculta profile layers from horizontal sections of authoritative STEP B-reps. Run `python cad/scripts/rebuild-step-profiles.py --kind standard`, `--kind saddle`, `--kind plate-left`, `--kind plate-right`, or `--kind battery-door` to rebuild one part. These local rebuilds require the ignored original STEP references at the paths in the script. Each generated source and section report records its STEP hash and sampling tolerances. Run `python cad/scripts/compare-reference-profiles.py --kind caps`, `--kind plates`, or `--kind battery-door` to strictly validate and compare native surfaces. The door source remains in the reference's local coordinate system; its installed transform and clearance must be established before assembly. Physical fit remains a separate, untested check.

`python cad/keycaps/tools/build_cap_layout.py --format glb --preview-size 2048 --view iso` builds a strict cap-only layout with 36 standard and 6 saddle instances from the firmware placement data. Its Z=15 mm datum remains provisional. This preview is not a full keyboard assembly.

The `assembly` command is intentionally gated. It exits with status 4, lists the remaining inputs from `cad/STATUS.json`, and writes no output until the complete left housing/palm rest, verified battery-door placement/mount, and fitted hardware/mounts are available. CI checks this gate so incomplete work cannot look like a completed assembly.

`cad/STATUS.json` records reference source, native source, strict result, dimensional accuracy, and physical-fit status as separate fields. FeatureScript sources are tracked. STEP files are kept only in the local ignored working copy; provide the original files at the documented paths to rebuild native profiles or rerun reference comparisons. The committed Sculta models, comparison reports, and strict CAD checks do not require STEP files.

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

- `porta-john-cad-review-<run>-<attempt>` contains the partial assembly scenes, PNG previews, native component GLBs and STLs, strict validation JSON, the assembly blocker report, and the review manifest.
- `porta-john-layout-<run>-<attempt>` contains layout and ZMK visual audit reports.

Open the **CAD validation** workflow run on GitHub and download its artifact from the run summary. Generated binaries and reports stay under ignored `cad/generated/`; they are not committed to Git. The CAD review artifact does not contain STEP files.

`python cad/scripts/build-development-review.py` creates capped partial assembled, exploded, underside, and exploded-underside scenes after the cap layout source has been built. It includes the current native left keywell, center returns, right housing candidate, underside plates, and 36 standard plus 6 saddle cap placements. It labels all solids as native geometry and includes no reference solids. The battery-door candidate appears only in exploded views under `UNPLACED/NATIVE`; its installation transform is unresolved. The scenes are review previews, not a fit-validated full assembly. Their manifest separates strict component status, reference geometry, dimensional status, and physical-fit status. Iso previews render at 4096 pixels. Sculta limits custom-camera underside renders to 2048 pixels.

CI also renders 2048-pixel individual previews and exports GLB/STL files for the left keywell, center returns, right seats, both caps, both plates, and battery door. Each part has a separate strict validation JSON report. Reference comparisons require the ignored local STEP inputs and are not included in these native-only GitHub artifacts.

See [CAD quality contract](QUALITY.md) for the distinction between strict evaluation, printable topology, smooth feature-based CAD and verified physical fit.
