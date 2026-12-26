# Optional 12-position extended native Jost Bold symbol style

Additional analytic native outlines: Super/GUI diamond, Control chevron, Enter bent return arrow, Shift outline arrow. Existing Backspace, Tab, Alt and Esc source is retained unchanged. Firmware-derived overrides exactly positions 0,11,12,17,18,19,24,36,37,38,39,41. Jost Bold text remains unchanged for other labels. Layer roles ivory/teal/amber and transparent layer blanks are unchanged. No fallback for recognized icon labels.

From a private work directory, recreate the existing native source sibling layout:

- copy `dec26-native-icon-legends/native_legend_icons.py` and these new scripts to `keycap-legends/`.
- copy `dec26-jost-native-legend/{native_legend_inlay_cached.py,legend_audit.py,normalize_jost_for_cad.py}`, `dec26-jost-component-stroke-proof/component_stroke_audit.py`, and `dec26-keycap-legend-proofs/{legends-map.json,native-cap-layout.json,firmware-source-manifest.json}` to that directory.
- copy `dec25-swarm/center-power/mesh_audit.py` to `center-hardware/`.
- generate `standard-cap-poles/standard-v22-transverse-direct.step` from `dec25-followup/standard-cap-transverse/standard_shell_v22_transverse.py`; generate `saddle-cap/transverse-sphere/native-saddle-transverse.step` from `dec25-swarm/saddle-v23/saddle_r6_v23.py` (with its two sibling source imports, argument 1 for R1).
- Install CadQuery2.7.0, NumPy, SciPy, Pillow, fontTools and skia-pathops. Use the actual original Jost_700Bold.ttf SHA91be837d35c480fed6cf2eeab95f78f5d868dbce9bdfcbfcc065bd053be47f1b.

Inside `keycap-legends/`:

    python normalize_jost_for_cad.py --font /path/to/Jost_700Bold.ttf --map legends-map.json --out jost-native/Jost_700Bold-vector-union.ttf
    python native_legend_icons_extended.py --out native-extended 39
    python native_legend_icons_extended.py --out native-extended
    python native_legend_icons_extended.py --out native-extended --all
    python audit_extended_style.py --source native-extended --validator /path/to/repository/cad/v22/swarm-validation --out extended-independent.json

Default regenerates exactly all twelve required override positions; `--all` includes the 30 text remainder caps. Native build and per-key material gates plus independent raw closure; all 42 required before a production color plate. This checkpoint does not itself certify a printable 42-key set. See observed pre-reset evidence; regenerate for durable proofs, test the physical sample before production. Original text and eight-position style remain separate.

## Recovered durable proof
Following the runtime reset, position39 saddle Enter was cold-regenerated again from tracked native saddle source and exact Jost SHA. Both untouched native color meshes passed standalone independent raw; BRep directed material difference0/0, exact fit overlap/outside0, per-component .4/.2 projected width preserved. Actual source-side proof files are recorded here. No fabricated render, no geometry changes. `render_native_proof.py` uses exact audit SHA, original triangle coordinates and per-pixel depth, without studio proxy overlays. Only position39 proof survived by durable upload after reset; remaining required positions still need complete fresh durable audit.

Additional durable position41 right Shift saddle proof: actual source .32mm conformal inlay, native base/color material reassembly0/0, overlap0/outside0, per-component .4/.2 icon stroke and both untouched raw files independently pass. Actual outline is a single native closed round-join stroke (nominal .8mm), not a font fallback. See evidence/rshift41. Only positions39 and41 have durable post-reset audits in this version.

Additional durable position24 left Shift standard native cap: source cold regenerated standard profile; native base/color materials directed reassembly0/0, overlap0/outside0 and .4/.2 icon per-component projected pass, both independent raw files pass. Exact same closed analytic rooted arrow as saddle position41. Durable audited positions now 24,39,41 (3/12 required override positions).
