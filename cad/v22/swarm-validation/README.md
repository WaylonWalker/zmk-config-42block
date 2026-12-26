# Independent CAD validation

Run these checks on the actual STEP, raw binary STL and package files. Python 3.11 or newer is required. The STEP check uses the pinned OpenCascade bindings. The STL and package checks use the standard library and the adjacent `overnight-mesh-qa` topology audit from this checkout.

```sh
python -m pip install -r cad/v22/swarm-validation/requirements.txt
python cad/v22/swarm-validation/validate.py step part.step --expected-solids 1
python cad/v22/swarm-validation/validate.py stl part.stl --expected-components 1
python cad/v22/swarm-validation/validate.py closure delivery.zip SHA256SUMS
python cad/v22/swarm-validation/validate.py closure delivery/ SHA256SUMS
python -m unittest discover -s cad/v22/swarm-validation -v
```

Each check emits one JSON report with a `passed` boolean. Exit 0 means pass, 1 means a completed check found a mismatch or defect, and 2 means an input, dependency, or execution error. To bind a STEP, STL or ZIP to a known file, pass `--sha256 DIGEST`. The commands read input files in place. The STEP command creates a temporary roundtrip file and removes it after the check.

## STEP

The validator transfers all OpenCascade STEP roots in millimeters, checks the imported BRep, and requires solid-only parts, closed shells, finite bounds and positive signed solid volumes. Pass `--expected-solids` when the design count is known. The report includes aggregate and per-solid bounds in `[xmin, ymin, zmin, xmax, ymax, zmax]` order and volumes in mm³. OpenCascade evaluates the bounds and adaptively integrates the BRep surfaces without triangulation. The volume is required to converge at the reported relative integration error of at most 1e−8. This numerical integration gate is separate from the before/after volume tolerance.

The roundtrip writes the imported BRep as STEP, reimports it and repeats the same checks. It requires the same solid count and matches individual solids regardless of order. The default bound tolerance is 0.0001 mm for each of the six coordinates. The default volume limit is the greater of 0.001 mm³ or one millionth of the original imported volume, applied to each solid and the total. Override these with `--bounds-tol-mm`, `--volume-abs-tol-mm3` and `--volume-rel-tol` when a proof has its own documented tolerances.

The BRep verdict applies to the shape after the standard OpenCascade STEP translation. The roundtrip compares solid count, bounds and volume. Exact material equivalence, assembly overlap, mating features and dimensional fidelity to a design reference require additional checks.

## Raw binary STL

The check reads original float32 vertex coordinates and keeps the original facet winding. It tests edge incidence, edge-connected face components, vertex links, zero cross-product area in double precision and duplicate triangles, finite vertices and stored normals, and positive aggregate signed volume. Pass `--expected-components` when the design count is known. The inherited binary reader caps each input at 1,000,000 facets. Global triangle intersections, formation of individual enclosed cavities, and exact STEP-to-STL equivalence are outside this check.

## Package closure

Supply a trusted UTF-8 `SHA256SUMS` inventory with relative regular-file paths, one record per file. It uses the format emitted by `sha256sum`. The checker reports missing, extra and mismatched files. A manifest inside a directory is excluded from the payload. For ZIPs, supply the manifest outside the archive. ZIP members are hashed without extraction. Empty directories are ignored. Symlinks, duplicate archive paths and traversal paths fail the check.

Package closure verifies content against the supplied inventory. Tie the inventory or ZIP digest to the source run or release when you need provenance.

## Evidence limits

The original public reference was unavailable for this validation milestone. Roundtrip results cannot close a reference-fidelity gate. Sculta strict is a separate gate. A strict run blocked by Sculta's size or face limit stays unverified, even if raw topology passes. These checks do not certify printability or hardware fit.
