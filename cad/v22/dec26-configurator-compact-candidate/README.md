# Porta John Studio v4-family — viewport-first interface

A substantially redesigned local configurator for the genuine source-native Porta John CAD work. This release replaces the v3.1 painter-sorted canvas preview, which could incorrectly hide whole caps during orbit.

## Try the standalone layout first

Download `porta-john-studio-v4-family.html`, open it in a normal local browser, and drag to orbit the nominal 42-key layout. No network or third-party dependencies. Scroll to zoom, use Iso/Top/Front/Fit or arrow keys. The standalone file is explicitly offline, so actual CAD generation and Blender rendering are disabled.

## Run native builds

Python 3.11/3.12, CadQuery 2.7.0, NumPy/SciPy, optional Blender 4.3+:

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python server.py
```

Open **http://127.0.0.1:8765**. One target dropdown and one Build CAD action. The default is the exact nominal full 42-key rounded upper proof. Choose Right or Left for quicker single-side proof. The inspector reveals only controls pertinent to the selected target; geometry details, manual key layout, studio quality and downloads are progressively disclosed.

## Real viewport depth

- `viewer.js` is an independent dependency-free WebGL renderer. Uses depth-enabled context, actual per-pixel GPU depth test, clears both depth and color buffers each draw, draws triangles with GPU buffers and no painter sorting. Stable fixed camera fit and yaw-based camera orientation, including top view. Raw STL triangle coordinates are immutable; exploded stock X shifts are visualization uniforms only.
- **Layout** is a fast dimensional proxy with rounded cap envelopes, simplified plate or uncut stock envelope. It is labeled as such and not a native case model.
- **CAD** orbit displays the actual binary STL geometry of a completed native build. No substituted mesh.
- **Studio** is a real Blender Cycles image of the completed actual CAD mesh, not a generated concept image. Material and quality settings remain under Studio settings.
- No-WebGL fallback is an explicitly labeled top-down layout only, not an inaccurate actual CAD renderer.

The old painter sorted whole face centroid depths, which caused large plate polygons to overpaint nearer keys. The new renderer removes that algorithm entirely.

## Family presets and connection intent

The family selector uses the exact original dimensional layout equations with 19mm pitch and unchanged shoulder gap/thumb placement:

- **42 original:** 360×185mm, 6×3 + three thumbs each.
- **36 full-width:** 360×185mm; removes outermost duplicated pinky column each hand then shifts the whole key/thumb cluster +9.5mm outward in world X per hand, +19mm total shoulder opening by default. Source-proven discrete +6/+9.5/+12 mm per-hand choices preserve 19mm pitch and stock.
- **36 narrow:** 322×185mm, same five finger columns, stock half-width and wrist center −19mm each.
- **54 extended:** 360×204mm, adds a fourth rear finger row. Native rear stock and seam group extended along the exact row vector.

The live layout uses a common fit datum and dimensioned footprint proxy for comparison. Actual family build stages are **native uncut joined stock**, **native joined three-piece seam stock** (nominal 0.10mm seam) and **true independent closed two-half stock**. The latter creates new source-dimensioned protective inner wall per hand, never simply removes a center from joined geometry. Wide36 shoulder changes actually move native seam and source layout in world X. These stages have independent source BRep proofs; actual HTTP proofs passed narrow36 joined seam, edited wide36 +12 joined seam, and nominal wide36 independent closed stock (two valid BReps, per-half raw audit and individual files). Variant full lower repeated cuts, hardware, cable routing and complete independent keyboard electronics are not claimed. Actual independent closed stock geometry (two sides, no center) is validated separately. Native representative cuts/rounded wells verified by family agent are included as source proof reports but not offered as full variant generation. Original42 retains all existing validated native routes.

A collapsed **Connection intent** section stores selections per family: joined/true split selects actual uncut stock architecture; one or two USB ports, side and front/rear edge in keyboard plan (+Y rear away from palms, −Y front wrist edge), independent single-controller/dual-controller/undetermined electronics, and optional TPS43/TrackPoint/trackball intent. Export JSON separately. USB/controller/pointing parameters are requirements only: CAD Build never receives them, no physical ports or pointing modules are cut. Controller, mount, board, cable, firmware and clearance still unverified. Source split geometry is a new independently closed stock outline, not a deleted center.

## Native targets

The original v3.1 native generator and Cycles source files are unchanged. The additional family module and backend use the independently authored native parameterized family stock/seam source.

1. **Porta John · rounded upper**: actual source-native exact nominal original-layout seam/right/left upper-seat proof, original Sketch3 anti-spike and true analytic R4/R80 tangent arc cap-well geometry. Constrained seam gap 0.10–0.40mm, vertical R3.9–4.0, shallow thumb R78–80. Nominal original parameters; manual layout/outer edits are not applied. Actual right API independently verified against source-generated CAD. Both sides independently validated by geometry agent; both-hand HTTP path is supported but not repeated for this UI release.
2. **Porta John · split stock**: original 16-entity seam path, actual swept cutter/mirrored cut of native stock. Three uncut solids with separate STEP/STL. Verified 0.10 and 0.40mm native gap endpoints. Visual explode per side does not alter files. No M4 holes/covers/keys yet.
3. **Porta John · uncut stock**: source-native outer extrusion, wrist revolve and real fillets/chamfer. No key/seam/controller/wiring features.
4. **Solid 1×3 fit sample**: genuine solid-body sample with full native provisional v2 switch tools and support-conscious peaked wiring groove. Fixed grid, provisional lower socket, actual fit untested.
5. Advanced targets: flat upper seat proof (editable layout, one hand/common Z), legacy pointed upper proof (manual positions, still retains fins), and explicitly legacy hollow 2×3.

Actual CAD may take minutes. Upper seat/cap proof is not a completed keyboard: lower socket, routing, M4 joining hardware, controller, covers, physical print/fit support-free certification pending. Native raw mesh and orientation checks are geometry evidence only, not a slicer. No public hosting or GitHub push.

## Implementation

- `index.html/style.css/app.js/viewer.js/family.js`: redesigned dependency-free frontend.
- `server.py`: Python stdlib loopback HTTP queue; serves viewer.js and family.js.
- `family.py/family_cap_well_round.py/split_stock.py/generate_family.py/family-specs.json`: exact native family equations and verified-stock/split route. Original rounded proof source remains separate; no unsupported variant full cut route.
- Native source files inherited unchanged from validated v3.1, including `generate_rounded.py`, `cap_well_round.py`, `thumb_cleanup.py`, seam and verification modules.
- `tests/`: previous native validation outputs and current UI/math/HTTP tests. No original CAD, private reference STEP, or generated binary jobs distributed.
- All files local; do not expose the server directly publicly without authentication, job isolation and quotas.

## Isolated compact joined candidate
A separate 36 · Compact candidate selector shows the exact source-native 289mm stock footprint and −16.5mm rigid move per hand (107mm shoulder opening). The old canonical narrow 322mm build preset remains unchanged. The candidate is preview-only and cannot send a backend build request. Hidden in standalone mode, which retains only 36/42/54 canonical choices. Native source stock, seams and representative cuts are independently proven; final full hardware/wires/M4 integration and physical print are pending. Actual viewport geometry source parity and mocked UI no-POST guard tested, not browser screenshot claim. `preview-proof/emit.cjs` emits exact viewport proxy triangles for rendering the comparison only.

## Editable two-key rounded coupon

Under **42 · Original**, select **Advanced proof models → Rounded upper · two-key coupon**. Set **Key pitch** to 21–24 mm and use **Build CAD**. The builder places two native MX upper seats and their R4 cap wells at X = ±pitch/2 in a fixed 50 × 30 mm blank. This coupon covers only the two upper seats. The full **Rounded upper** target still uses the nominal original layout, and **36 · Compact candidate** remains a layout preview.

The coupon accepts `POST /api/coupon` with a numeric `pitch_mm`. It exports `plate.step`, binary `plate.stl`, and `result.json`. From this directory with the pinned Python requirements available, run a direct build or replay both loopback builds:

```sh
out=$(mktemp -d)
printf '{"pitch_mm":21}\n' > "$out/input.json"
python generate_coupon.py "$out/input.json" "$out"
python tests/verify_coupon.py --out "$out/http-proof"
node tests/ui-smoke.cjs
```

The replay imports each STEP as one valid solid and reads each raw STL directly. In both formats, it checks that the lower seat and upper well centers move from ±10.5 mm to ±12 mm while the outer blank dimensions stay fixed. Each raw mesh passes the crossing screen and the independent manifold and vertex-link audit. The replay also checks that six unsupported requests are rejected before a job is created.
