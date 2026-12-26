# Porta John Studio v4 — viewport-first interface

A substantially redesigned local configurator for the genuine source-native Porta John CAD work. This release replaces the v3.1 painter-sorted canvas preview, which could incorrectly hide whole caps during orbit.

## Try the standalone layout first

Download `porta-john-studio-v4.html`, open it in a normal local browser, and drag to orbit the nominal 42-key layout. No network or third-party dependencies. Scroll to zoom, use Iso/Top/Front/Fit or arrow keys. The standalone file is explicitly offline, so actual CAD generation and Blender rendering are disabled.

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

## Native targets

The v3.1 native generator and Cycles source files are unchanged.

1. **Porta John · rounded upper**: actual source-native exact nominal original-layout seam/right/left upper-seat proof, original Sketch3 anti-spike and true analytic R4/R80 tangent arc cap-well geometry. Constrained seam gap 0.10–0.40mm, vertical R3.9–4.0, shallow thumb R78–80. Nominal original parameters; manual layout/outer edits are not applied. Actual right API independently verified against source-generated CAD. Both sides independently validated by geometry agent; both-hand HTTP path is supported but not repeated for this UI release.
2. **Porta John · split stock**: original 16-entity seam path, actual swept cutter/mirrored cut of native stock. Three uncut solids with separate STEP/STL. Verified 0.10 and 0.40mm native gap endpoints. Visual explode per side does not alter files. No M4 holes/covers/keys yet.
3. **Porta John · uncut stock**: source-native outer extrusion, wrist revolve and real fillets/chamfer. No key/seam/controller/wiring features.
4. **Solid 1×3 fit sample**: genuine solid-body sample with full native provisional v2 switch tools and support-conscious peaked wiring groove. Fixed grid, provisional lower socket, actual fit untested.
5. Advanced targets: flat upper seat proof (editable layout, one hand/common Z), legacy pointed upper proof (manual positions, still retains fins), and explicitly legacy hollow 2×3.

Actual CAD may take minutes. Upper seat/cap proof is not a completed keyboard: lower socket, routing, M4 joining hardware, controller, covers, physical print/fit support-free certification pending. Native raw mesh and orientation checks are geometry evidence only, not a slicer. No public hosting or GitHub push.

## Implementation

- `index.html/style.css/app.js/viewer.js`: redesigned dependency-free frontend.
- `server.py`: Python stdlib loopback HTTP queue; now serves viewer.js.
- Native source files inherited unchanged from validated v3.1, including `generate_rounded.py`, `cap_well_round.py`, `thumb_cleanup.py`, seam and verification modules.
- `tests/`: previous native validation outputs and current UI/math/HTTP tests. No original CAD, private reference STEP, or generated binary jobs distributed.
- All files local; do not expose the server directly publicly without authentication, job isolation and quotas.
