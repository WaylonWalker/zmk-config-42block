# Presentation workstream handoff

## Checkpoint

- Branch: `coord/portajohn-e97-presentation`
- Base: `e97e3485e274074e3a7dd338a504ae193193461f`
- Evidence/implementation payload commit immediately before this handoff: `ee8f866f478ad027fc8f05e45f1604602abb1546`
- Payload: native STEP/STL artifact provenance, three Blender/Cycles images, the exact-base firmware matrix SVG, and reproduction/check scripts.

## Verified

- GitHub Actions run `52038115222` metadata for `native-proof-left` (`17946908771`), `native-proof-right` (`17947706859`), and `native-proof-center` (`17946933296`) all state source commit `e97e3485e274074e3a7dd338a504ae193193461f`.
- The renderer checked each downloaded STEP and STL's byte count and SHA-256 against its CI build metadata before loading the STL into Blender 5.3.0/Cycles.
- Three separate 1280 × 960 renders were written: left, right, and center. They are not arranged as an assembly.
- The matrix map is generated from `cad/routing/data/portajohn-firmware-netlist.json`; it displays the source's declared logical matrix and limitations.
- `python cad/v22/coord-e97-presentation/draw_matrix.py` completed.
- `python cad/v22/coord-e97-presentation/verify_evidence.py` passed.
- `file cad/v22/coord-e97-presentation/renders/*.png` confirmed all three PNG dimensions; `git diff --cached --check` passed before the payload commit.

## Reproduce

With GitHub CLI authenticated and the pinned CI artifacts available:

```sh
python cad/v22/coord-e97-presentation/render_native.py
python cad/v22/coord-e97-presentation/draw_matrix.py
python cad/v22/coord-e97-presentation/verify_evidence.py
```

`render_native.py` downloads run `52038115222` artifacts if its local ignored cache is absent. It refuses an unexpected source commit or any source hash/size mismatch.

## Remaining scope and blockers

- No presentation implementation work remains in this stream.
- The CI metadata explicitly labels the artifacts engineering proof, not manufacturing release. It says wiring, controller, fasteners, covers, physical printing and fit are not fully integrated, and the topology screen is not an exhaustive self-intersection test.
- The matrix source still leaves terminal ports, MCU pad coordinates, and physical thumb electrical mapping unverified. The SVG is a logical matrix map, not a validated harness.
- The downloaded CI inputs are ignored and not committed; fresh reproduction requires GitHub access and continued availability of the pinned run's artifacts.
- No blocker prevented the render or verification commands in this checkout.
