# Native STL engineering views

Run from a repository checkout with Python 3.12, the dependencies in
`requirements.txt`, and a C++17 compiler. The CLI reuses
`../native-gallery-ci/raster.cpp` and runs without a display or system fonts.

```sh
python -m pip install -r cad/v22/swarm-render/requirements.txt
python cad/v22/swarm-render/render.py --input native-stls --output native-views
```

The input directory may contain one or more binary STLs. Put them in a shared
assembly coordinate frame to get an assembly view. The CLI uses source positions
and never auto-aligns or scales parts relative to each other. Use the world-space
exports of parts shipped with both world and print STLs. The output directory
must be new or empty.

Outputs are `top.png`, `underside.png`, `front.png`, `rear.png`, `iso.png`,
and `render-manifest.json`. Front and rear look from −Y and +Y respectively, with
+Z up. The optional `section.png` traces the XZ intersection of the source facets
at the scene's Y midpoint or an explicit `--section-y` in STL units. It is a
contour diagnostic and omits coplanar facets. The manifest records the chosen
plane and segment count, including sections with no intersection.

## CI inputs and provenance

Use `--scene` to select inputs by basename and require their SHA-256 hashes.
Set `source_revision` to the full commit of the CAD build that produced them.
Use hashes from the build artifact manifest and verify that revision against
the upstream run before invoking this CLI. For example, with the extracted
Macro15 artifact:

```sh
python cad/v22/swarm-render/render.py \
  --input macro15-ci-artifact --output macro15-views \
  --scene cad/v22/swarm-render/scenes/macro15-direct.json
```

The scene may specify `exploded.matching_evidence` and `exploded.offsets`.
Supply evidence tying the distinct STLs to the same assembled pose, and give
each component its own XYZ translation in STL units. Only `exploded.png`
applies those translations, which are for inspection and carry no movement,
interference, or fit claim. The CLI rejects duplicate mesh bytes, missing
offsets, or identical offsets. Without an exploded layout it emits the
original-position views alone.

The output manifest records the supplied source revision, STL hashes, source
bounds, rendering source hashes, runtime versions, and PNG hashes. Keep it with
the PNGs and workflow checkout SHA. Pin the CI Python patch and compiler version
for byte comparisons. The local replay used x86-64, Python 3.12.13, GCC 16.2.1,
NumPy 2.3.5, and Pillow 13.0.0. To select a pinned compiler executable, use
`--compiler`.

| Scene | Pinned input artifact |
| --- | --- |
| `joined42.json` | [Joined42 gallery, run 51899193631](https://github.com/WaylonWalker/zmk-config-42block/actions/runs/51899193631/artifacts/17892453848) |
| `joined36-compact.json` | [Compact joined36 gallery, run 51897242406](https://github.com/WaylonWalker/zmk-config-42block/actions/runs/51897242406/artifacts/17892890743) |
| `joined36-narrow.json` | [Narrow joined36 gallery, run 51897242406](https://github.com/WaylonWalker/zmk-config-42block/actions/runs/51897242406/artifacts/17892399295) |
| `macro15-direct.json` | [Macro15 direct-board proof, run 51899193672](https://github.com/WaylonWalker/zmk-config-42block/actions/runs/51899193672/artifacts/17892973509) |

```sh
python -m unittest discover -s cad/v22/swarm-render
```
