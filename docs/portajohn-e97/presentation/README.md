# Porta John exact-base presentation evidence

This presentation bundle uses exact base commit
`e97e3485e274074e3a7dd338a504ae193193461f` on branch
`coord/portajohn-e97-presentation`.

## Native part renders

The three images are Blender/Cycles renders from the native CI STL artifacts
for the canonical joined Porta John 42: left, right, and center full-lower
parts. The pinned CI build metadata for each artifact names the exact source
commit, part variant, full lower-cut scope, and limitations. The renderer
checks each `.step` and `.stl` against the SHA-256 and byte count in that
metadata before rendering the STL. The parts are rendered separately and are
not assembled into a composite pose.

![Left native full-lower part, Blender Cycles](../../../cad/v22/coord-e97-presentation/renders/left-native-cycles.png)

![Right native full-lower part, Blender Cycles](../../../cad/v22/coord-e97-presentation/renders/right-native-cycles.png)

![Center native full-lower part, Blender Cycles](../../../cad/v22/coord-e97-presentation/renders/center-native-cycles.png)

Each CI artifact declares `native engineering proof, NOT manufacturing
release`. Its documented limits include wiring, controller, fasteners, covers,
physical printing and fit not being fully integrated, and topology checks not
being exhaustive self-intersection tests. These images do not establish an
assembled pose, physical fit, print readiness, a new harness, or any feature
outside the source parts. No claim is made about Dot's Mac corner, macro palm
sculpt, a joint, or a single-port feature.

## Firmware matrix map

[Firmware matrix map](firmware-matrix-map.svg) visualizes the exact-base
`cad/routing/data/portajohn-firmware-netlist.json`: 42 logical positions, four
row GPIOs, twelve column GPIOs, and the declared `col2row` diode direction.
The input says physical mapping is inferred from top-view ordering, while
socket terminal and MCU pad coordinates are unverified. The map cannot settle
those unknowns or validate physical thumb wiring. The separate
`cad/keyboards/layout/physical-matrix-v7.json` is explicitly physical grouping,
not a firmware netlist, and leaves thumb electrical mapping and terminal ports
outstanding.

## Reproduction and provenance

From the repository root, with GitHub CLI authenticated for the repository and
Blender 5.3.0 available:

```sh
python cad/v22/coord-e97-presentation/render_native.py
python cad/v22/coord-e97-presentation/draw_matrix.py
python cad/v22/coord-e97-presentation/verify_evidence.py
```

The renderer fetches native-proof-left, native-proof-right, and
native-proof-center from GitHub Actions run `52038115222` when the local task
cache is absent. It checks their build metadata has the exact base and verifies
each STEP/STL hash, then imports each STL directly into Blender and renders
Cycles PNGs. Run and artifact IDs plus the source file sizes and hashes are in
`cad/v22/coord-e97-presentation/provenance.json`. The recovered STEP/STL files
are intentionally left out of the commit; the script fetches them again from
the pinned run. CI artifact availability is required for a fresh reproduction.

The verifier checks base ancestry, pinned source metadata values, render PNG
signatures/sizes/hashes, and the SVG. Rendering adds presentation materials,
lighting, camera, and floor only; it does not modify the input model.
