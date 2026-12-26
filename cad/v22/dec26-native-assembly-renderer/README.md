# Native assembly preview + studio pipeline
Source-native artifacts only. `catalog.json` pins 62 explicit actual CAD artifacts, evidence and eight joined/split variant scopes. It is a reviewed workspace snapshot, not a published assembled product. Raw private owner photos/reference geometry are not included. All `assembly-ready` routes currently **blocked**.

## Usage
Requires Python + CadQuery + NumPy and Blender 4.x (Python/Pillow only for optional presentation). Keep the source artifact tree under an explicit `--root` (default relative to this directory). The pinned registry uses relative paths and hashes. It does not fetch anything. It deliberately rejects missing source, missing evidence, changed bytes/hashes, wrong variant, superseded/donor/private paths, invalid BRep, malformed or zero-area binary STL. Native STEP tessellation cache is source-hash/mesh-hash/settings bound; no mesh repair or placeholder. Refresh catalog only with deliberate source-stage review, never as fallback after a rejection.

```
python build_scene.py --mode gallery --component akko-v3 --component socket-v2 --component m4-common-thread --out review-gallery
blender -b -t 3 -P render_native.py -- --scene review-gallery/scene.json --out review-gallery/preview.png --mode fast
blender -b -t 3 -P render_native.py -- --scene review-gallery/scene.json --out review-gallery/studio.png --mode studio --samples 32
python build_scene.py --mode layout-review --variant split36 --cap-z-mm 17 --split-spacing 18 --split-yaw 9 --out split-review
blender -b -t 3 -P render_native.py -- --scene split-review/scene.json --out split-review/preview.png --mode fast
python build_scene.py --mode gallery --component macro15-natural-manifold-review --out macro-under --camera underside
blender -b -t 3 -P render_native.py -- --scene macro-under/scene.json --out macro-under/preview.png --mode wire-diagnostic
```

`gallery` independently centers real native components as a presentation, not installed positions. `layout-review` uses source-pinned representative native body proofs and actual native cap meshes. Exact layout key IDs, XY/yaw and counts are bound to body proof metadata. Cap Z must be explicit (17mm prior proxy only), enough explosion required, optional `--include-switches-sockets` adds actual positives at explicitly unverified local poses (source fit conflicts known). Canonical split36/42/54 have zero built-in yaw with user desk arrangement; rigid transforms preserve per-hand source geometry. Existing joined narrow322 remains canonical; 289 compact candidate isolated. Latest joined42 left/right/center sources are valid independent subsystems but integration not coordinated: whole layout/assembly rejects, galleries only.

Future `assembly-review` requires `review_assembly_placements` in variant with explicit source-native placement evidence. `assembly-ready` requires source-pinned `release_evidence` JSON matching variant and `native_assembly_geometry_verified:true`, nonempty `release_required_roles`, `release_assembly_placements`, each asset `verified-assembly` and evidence binding exact asset ID/source hash/transform/pose. Per-placement `placement_evidence` is a pinned native reviewed JSON `{variant, placements: {placement_id: {asset,source_sha256,translation_mm,rotation_xyz_deg,pose_class,native_assembly_pose_verified}}}`. A world source may only have physical identity pose in reviewed assembly; explosion is visualization-only. No renderer certifies physical fit, spring/clearance/firmware/wiring/printing. Current variant-specific pending roles explicit; no actual purchased tactile/slide switch placeholders or reused covers across unrelated variants. Obsolete Ø8.5 battery screw recess blocked; actual common standard door and seated source screw registered separately.

Blender Workbench `fast` / `wire-diagnostic` is real source mesh opaque color, latter brighter cavity/edge lighting and underside camera. Cycles `studio` uses actual transparent lid, material shading, lights, physical dimensions proportioned by framing parent; geometry untouched. All renderer hashes rechecked including registry at launch. Output PNG and `.render.json` capture actual camera framing, native asset count, no physical fit claim. Optional `--save-blend` local only. Same native group source geometry linked across cap/switch instances. Denoising unavailable in this build; sample count adjustable.

## Proofs actually run
- Actual independent 9 mesh assets / 155,070 triangles (Akko, socket, M4) in Workbench (~13s) and Cycles (16 samples, 900×650, ~46s), no geometry edits.
- Actual split36 preview 38 native instances / 2,972,322 instanced triangles / four unique meshes; two representative bodies + source-native 36 caps, explicit provisional exploded placement. Workbench ~95s. Not a full cut or assembled fit.
- Real bright underside comparison macro15 prior and natural manifold native 646,740 vs 645,670 triangles, same camera, no wire overlays. Candidate support/mating separate.
- Real rejection tests: missing, changed, superseded, variant incompatible, mixed original assembly, unverified nominal Z, unverified review/release. JSON results included.
