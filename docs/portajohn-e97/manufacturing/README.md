# Porta John e97 manufacturing evidence

This package records software slicing evidence for all five exact `joined42` full-lower STLs from CI. It is engineering-preview evidence, not a print release. The pinned gallery manifest still marks routing/controller integration, covers, fasteners, physical printing and fit as incomplete.

## Actual slice results

See [`slice-results.json`](slice-results.json). Bambu Studio 02.09.02.65, Bambu Lab A1 0.4 mm, 0.20 mm Standard, two walls, inherited 15% infill, supports disabled and auto brim produced:

- Right shell: 119.70 g, 3 h 37 m 48 s model time; 303 Bridge feature sections; non-critical floating-regions warning.
- Left shell: 120.77 g, 3 h 40 m 31 s; 298 Bridge feature sections; no part-specific warning.
- Center shell: 106.24 g, 2 h 4 m 5 s; 32 Bridge feature sections; non-critical floating-cantilever warning.
- Power holder: 0.88 g, 6 m 7 s; 7 Bridge feature sections; non-critical floating-cantilever warning.
- Power grip: 0.21 g, 1 m 45 s; 1 Bridge feature section; no part-specific warning.

The combined slicer model time is 9 h 30 m 16 s and total estimated printer time is 9 h 31 m 51 s. Total reported filament is 347.80 g. Bridge tags are G-code feature-section counts, not unique spans or a bridge-quality pass. Bambu's common CLI notices say that the uncolored STL has no filament colors and that the support preset defaults to organic; the effective profile has support generation disabled. The per-part floating warnings are retained in the JSON.

## Profiles and mass basis

The first pass used sparse `--load-settings` JSONs and inherited an unintended 200 × 200 mm plate plus incomplete process and filament defaults. The replay now recursively resolves each selected preset through its installed parent chain before CLI load. The three complete flattened machine, process and stock PLA Basic configs are saved in `profiles/`; Bambu's own `--export-settings` output is saved as `profiles/effective-cli-settings.json`. Machine G-code include preset names are also recorded in `slice-results.json` and remain available from the installed Bambu profile tree.

Both CLI exported settings and each sliced 3MF's `Metadata/project_settings.config` report `['0x0','256x0','256x256','0x256']`, 256 mm height, A1 0.4 mm nozzle, 15% infill, support disabled, and installed PLA Basic density 1.26 g/cm³. This supersedes the earlier incomplete 1.24 g/cm³ override and 20% infill estimates. At an assumed $20/kg, the five slices total $6.96 in reported filament. `estimates.json` gives numbered process-based timing ranges for future inspection and full assembly; none are measured task times.

## Source traceability, replay and validation

Run `./replay-slices.sh /path/to/output-dir` with `gh`, `bambu-studio`, Python 3, `unzip`, and the installed Bambu profile resources. It downloads artifact `gallery-joined42` (run `52038115222`, artifact ID `17946968790`), verifies the five pinned input hashes, resolves and compares full profiles, slices every mesh, exports settings and 3MFs, then runs `validate_slices.py`. Set `BAMBU_PROFILE_ROOT` or `BAMBU_DATADIR` to use a non-default Bambu Studio installation/configuration.

The original source commit is `e97e3485e274074e3a7dd338a504ae193193461f`. Source STL hashes are validated before slicing; slicer bed placement lives in each 3MF and no placement transform is baked into an input STL. `validate_evidence.py` checks source/report consistency; `validate_slices.py` checks replayed 3MF archives, complete effective settings, time/weight metadata, disabled supports and bridge counts.

## Physical and scope limits

No physical print, fit inspection, bridge-quality check, electrical test, load test or assembly has been performed. Slicer estimates cannot establish physical fit, printability, strength, actual spool mass or bench time. Use [`inspection-checklist.md`](inspection-checklist.md) for future disposition and actual measured observations. The full first-article timing range includes conditional fastener, harness and electrical bench work whose geometry or hardware is not yet integrated or approved.
