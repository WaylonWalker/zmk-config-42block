# Native Porta John standard CAD proof in CI

The canonical joined 42 is regenerated from committed native source only.
No user original STEP/STL or artifacts are downloaded. The matrix independently
builds the two full 21-key side bodies (rounded, true seam, exact 0.05 topology
marker, V9a lower cuts and 1 mm top keywell chamfer), and a native center with all seam-crossing switch negatives, exact native inner
rim equivalence, source-native battery/reset/front insert/power pockets and separate real
native printed power holder/grip. The installed switch body itself is not
asserted to be a known purchased electrical component.
 
- Standard images: top, underside, isometric, two actual source-key-local XZ
  sections, and combined overview. Direct CPU depth raster of untouched
  source-generated STL triangles. No imported original geometry, AI, or repair.
- Mesh gate: exact binary STL coordinates, duplicates, degeneracy, boundaries,
  edge incidence/winding, one component and positive signed volume. Center independently requires zero directed BRep material difference from the native crossover predecessor. This is
  not a complete triangle intersection, slicer, physical fit or manufacturing
  certificate. Source-native marker and lower/cap stage guards also run.
- Pushes on the recovery branch rebuild the **full** canonical standard proof.
  Manual `smoke` only cuts one complete lower key per hand, but still regenerates
  all upper seats, actual rim and seam-crossing center. It is clearly labeled.
- GitHub Actions creates downloadable STEP/STL/JSON source proof logs plus PNG
  render artifacts, 14-day retention. No generated CAD is committed to the source branch. Concurrent
  superseded runs may be cancelled so the newest checkpoint can finish.
- Full wiring, nRF holder integration, hidden M4 fasteners, final covers,
  assembly clearance, split/variant hardware and physical printing remain
  work in progress; CI proof is not a ready-to-print release.
- Stage pointers are explicit to keep the proof reproducible. When a later
  geometry milestone is integrated into the canonical design, update the build
  script to its source entrypoint, not an imported STEP or cached output.
 
Local:
```sh
python -m pip install -r cad/v22/native-proof-ci/requirements.txt
for part in left right center; do
  python cad/v22/native-proof-ci/build_component.py "$part" --scope full --output proof-input
done
python cad/v22/native-proof-ci/render_proof.py --input proof-input --output proof-views
```

The renderer needs a C++17 compiler and DejaVu Sans fonts. The CI workflow
is independent from the existing firmware and Sculta validation workflows.

The companion [native CAD gallery](../../../docs/cad-gallery.md) rebuilds other verified variant proof scopes from source, publishes only validated PNGs and metadata to a separate generated branch, and provides clearly labeled engineering proof downloads. A representative gallery variant contains three native lower cuts per hand, not a complete keyboard. Durable public assets require a separately reviewed draft prerelease.
