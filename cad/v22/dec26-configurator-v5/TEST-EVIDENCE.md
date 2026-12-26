# Observed V5 tests

All below ran in the isolated actual repository checkout. **No browser screenshot
or genuine GPU browser session is asserted.** Local Chromium executable was
missing and the cloud browser's loopback URL refused. The Node tests use
recording DOM/GL doubles, with actual source files and actual HTTP geometry
assets. Independent rasterization below uses direct actual native STL vertices.

| Gate | Observed |
|---|---|
| Real HTTP app assets and native source geometry | 10/10 presets, actual native STEP header and binary STL size/hash verified |
| Native CPU per-pixel visibility | 120/120 camera poses across all ten presets: every actual cap visible; reverse triangle instance draw order difference 0 pixels |
| Real Viewer pointer/wheel/key handlers | All actual cap/body instances drawn each orbit frame; shared buffer count 2–5; zero buffer uploads during 36 orbit moves, all ten models |
| Actual app selection/placement | Real app.js against real HTTP native assets: joined42 → narrow289 → canonical split36, rigid desk gap/yaw, Macro9→Macro15, actual native file links, rapid selection rejects stale result |
| Native 1×3 build | Genuine previous source-native full negative sample, 3 actual positions, valid native report |
| Final HTTP Studio route | Actual source-native preview 45-instance Cycles PNG, actual completed 3-key built-proof 4-instance Cycles PNG, actual 38-instance rigidly arranged split36 Studio PNG |
| High-quality Studio render | Actual 1440×1020 native-source Cycles image, 96 samples, source/mesh hash gates, actual 45 instances; no browser screenshot and no geometry/image generation |

Raw machine observations are in `tests/*observed.json` and
`tests/native-visibility-summary.json`. `tests/final-route-observed.json`
covers the final server with built-proof studio, not just the initial preview
server. `tests/app-interaction-observed.json` covers actual app source against
local HTTP native assets. `tests/studio-quality-observed.json` is the actual
high-sample render sidecar.

The initial final-route test caught duplicate Python job key registration;
corrected and final route rerun passed. The installed Blender lacks OIDN,
so V5 uses robust high-sample direct Cycles without unavailable denoising.
No original donor geometry, fake browser result, mesh repair or manufacturing
certification asserted.
