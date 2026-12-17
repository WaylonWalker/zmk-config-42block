# Porta John parameter contract

This is the first shared configuration for a future browser editor, command-line tools and CAD agents. It covers the two experimental loft-based keycaps; it is not a completed keyboard configurator.

- `cap.schema.json` is a closed versioned JSON Schema with field names, labels, units and input ranges.
- `portajohn-caps.json` reproduces the current native cap candidates exactly. Outer and inner profile sections are semi-parametric; sculpt, stem and saddle geometry have named parameters.
- `../keycaps/tools/cap_parameters.py` validates the schema and coupled constraints. The cap generator consumes the same document.

From the repository root:

```sh
python cad/keycaps/tools/build_smooth_caps.py --check
cp cad/configurator/portajohn-caps.json /tmp/my-caps.json
# Edit the copy with a text editor or agent.
python cad/keycaps/tools/build_smooth_caps.py --parameters /tmp/my-caps.json --output-dir /tmp/my-caps
sculta eval --strict --unit mm --out /tmp/my-caps/standard.glb /tmp/my-caps/mx-cap-standard.sculta
```

A changed parameter is an unvalidated design candidate. Input validation does not establish strict geometry, wall thickness, stem retention, switch travel, smoothness or physical fit. The current default caps themselves still fail shape fidelity and normal-continuity acceptance. Do not publish a custom design as printable solely because generation succeeds.

Future UI: render fields from the schema, edit a local draft, validate and export the same JSON, and request a strict backend or WASM build with the exact parameters and engine revision. Add independent geometry reports, then allow approved changes to become Git commits. One-off features should remain explicit source changes reviewed by an agent rather than arbitrary executable strings in JSON.

## Local browser workbench

Start the loopback-only server from the repository root:

```sh
python cad/configurator/serve.py
```

Open http://127.0.0.1:8765. Edit the shared parameter fields, import/export JSON, and build a 2048px actual native cap preview. The server checks the pinned Sculta version, generates source in a temporary directory, invokes strict evaluation with a fixed command, and returns the rendered PNG, GLB, source hash and build log. Downloads do not modify the checked-in CAD or firmware.

This is a local MVP, not a hosted service or general CAD editor. No raw executable source is accepted from the browser. The browser cannot run an agent or commit changes; use exported JSON and normal reviewed PRs for that. The build API is loopback-only with explicit allowed host/origin, bounded request size, single build concurrency and a timeout. The output is a strict-evaluated candidate, not a verified printable model. A future 3D viewer and independent mesh/fidelity reports can use the same source hash and parameter contract.
