# Request to Dot — missing native Porta John 42 assets

This film iteration uses only source-generated geometry. The parts below are still missing as native binaries, or exist only as local STEP without the catalog world mesh. Please send the native files, with hashes, and do not substitute donor or placeholder models.

## Missing native binaries

| Part | Catalog path | Catalog SHA-256 | Why it is needed |
|---|---|---|---|
| Battery door, standard recess | `center-door-standard-recess/out/door-standard-world.step` | `5108b307488c85e19042be114bc2c84a353eb33ed1388464255283885d51cf1f` | Bottom service door. Local generator needs sibling native STEP inputs that are not on disk. |
| Door seated M4 | `center-door-standard-recess/out/door-standard-seated-screw-world.step` | `0c69c07e00b9f04d0df2990b51b3d336a305d39ea5567841fbceb90218e2322a` | Door fastener in source world pose. |
| Bottom / service plate 0 | `broad-plate-standard-recess/out/plate-0-M4-service.step` | `966e9e1b6fb9c66c095a79ee676938e80ce31424c0795ec0ea9e2b1ce3d874b7` | Bottom cover. Generator needs the flush-door STEP checkpoint. |
| Bottom / service plate 1 | `broad-plate-standard-recess/out/plate-1-M4-service.step` | `8ab97483bee9085c23f8c24e5e29a948fc37c0ab241a4abd6ac3ad9a3eb70ae0` | Bottom cover. |
| Plate M4 stations | `broad-plate-standard-recess/standard-fit/*-common-M4.step` | see catalog | Five seated plate screws. Catalog says full station placement is not released. |
| Battery foil, world | `center-battery-m4-successor/out-measured-battery/foil-world.step` | `12b7dcbd4402e0015325f2c95840f21254dc75640d6b71728af18d4e6552a283` | Only local STEP is on disk. |
| Battery tape, world | `center-battery-m4-successor/out-measured-battery/tape-world.step` | `4a68dd151725306aea0c7067ba2fce9c7161f00aa1057f923c4c90ba246ce742` | Only local STEP is on disk. |
| nRF catalog STLs | `recovered-positive-hardware/out/nrf-v2-refined/nrf-v2-installed-*.stl` | see catalog | Native installed STEP exists. Catalog STL bytes are absent. |
| nRF holder catalog STL | `right-controller/positive-holder/out-v4-fit/nrf-holder-native-positioned.stl` | `42a713c46ade215cb0835e4dfce655d0c0468df4749abd8462b0be0df74c7789` | Native positioned STEP exists. Catalog STL bytes are absent. |
| Socket V2 catalog STLs | `recovered-positive-hardware/out/socket-detail-v2/socket-detail-v2-material-*.stl` | see catalog | Socket body fit is unresolved. |
| Purchased power switch positive | none registered | — | Catalog: missing actual purchased positive; no placeholder. |
| Purchased reset switch positive | none registered | — | Catalog: missing actual purchased tactile positive; no placeholder. |
| Switch install pose / fit report | none | — | Catalog: assumed install pose conflicts. Do not treat a seated switch image as fit. |
| Cap sitting datum | none | — | Layout uses prior proxy Z = 17 mm. Actual sitting datum is unverified. |
| Native Jost Bold inlay caps, 42 positions | `keycap-legends/inlay-all-cached/Jost-bold-vector-union/` | see jost-native-legend checkpoint | Native `cap-with-inlay-recess.stl` plus ivory/teal/amber legend STLs. Mapping is `dec26-keycap-legends/legends-map.json`. |
| Native icon legend caps | `dec26-native-icon-legends` / `dec26-native-icon-legends-extended` | see those checkpoints | Prefer graphic symbols for Tab, Bksp, Esc, Alt, GUI, Ctrl, Enter, Shift. Positions 0, 11, 12, 17, 18, 19, 24, 36, 37, 38, 39, 41. |
| Jost 700 Bold | original TTF SHA `91be837d35c480fed6cf2eeab95f78f5d868dbce9bdfcbfcc065bd053be47f1b` | documented | Needed to regenerate native inlays. Film currently has Jost Regular only. |
| Native cap STEP for inlay | `standard-cap-poles/standard-v22-transverse-direct.step`, `saddle-cap/transverse-sphere/native-saddle-transverse.step` | catalog cap hashes are STL | Inlay generator needs the native BRep, not a projected overlay. |

## Not requested as substitutes

- Macro15 / Macro9 bottom covers and battery doors. Those are different products.
- Downloads `mx-cap-non-print.step` and `mx-cap-saddle-non-print.step`. Those are private original references, not the native generated caps.
- Catalog `joined-original42` lowers. The film keeps the hash-verified gallery lowers. The catalog notes those later subsystem bodies are not a coordinated assembly.

Please reply with the native files or a note that a part is still unreleased.
