# Single USB connector location — source-only selector
Owner clarification: one functional USB connector per controller, selectable location. Dual live-port PCB/electronics are deferred. This adds an isolated mechanical review contract and optional bounded native preflight adapter; no production generator, existing family API, V9a switch geometry, case, electronics or catalog edited.

## Choices and evidence
Default is source-default. For original joined42 it resolves to source-known right outer holder pose (180,−60,0), yaw0, **retain original case, no new cut**. Explicit right-outer is identical. For all other variants source-default preserves that variant's existing source arrangement; does not invent a location or alter existing housing. Split means independent half design; here source-default only, no total controller/opening count assumed.

| Original 42 proposed location | World XYZ mm / yaw | Scope |
|---|---|---|
| Left outer | −180,−60,0 / 180° | Prior bounded stock/key-bbox/center screen clear; alternate only |
| Front right / left (palm/bottom) | ±135,−108,0 / −90° | Prior bounded screen clear; alternate only |
| Rear right / left (key-row/top) | ±135,77,0 / +90° | Rejected: 9 key bounding boxes each |
| Rear center | 0,77,0 / +90° | Rejected: battery cutter overlap 4536.2573 mm³ |
| Front center | 0,−48,0 / −90° | Rejected: battery/reset/power overlap 204.7599/1062.2152/1529.4872 mm³ |

Existing source original right integrated negative/positive holder native v4 static fit evidence is historical; full current coordinated housing, actual purchased USB plug/PCB, physical fit and print still open. No positive fit inferred from bounded screens. Rear/top and front/bottom are edge labels, not top/bottom Z-face cuts; ambiguous aliases reject. Source family metadata right/rear is **intent**, not actual integrated port.

Additional distinct compact289 candidate: isolated −16.5mm-per-hand inward shift and 289mm stock. Historical exact native full right pocket stock coverage 21305.9597768 mm³ equals actual whole coverage; zero full switch/center common. Its own source formula produces (135−19−16.5, −48−60, 0) = (99.5,−108,0), yaw−90. Review-only compact front-right is discoverable; no reuse of original42 preflight/layout for compact. Other alternate family variants are explicitly unscreened and blocked, including true split with independent hardware. Existing Macro9 USB-only aperture/Macro15 service proof retained as source-default, no other position claims.

## Use
Run from this directory:
- python -B selector.py --config default.json
- python -B selector.py --config front-left-review.json
- python -B selector.py --list joined42
- python -B selector.py --list joined36-compact
- python -B native_preflight.py --config front-left-review.json

Last command is **plan only**; no CadQuery imported. It lists exact pose and required native geometry roles. Selection accepts one scalar location, one controller-port intent, only a single-opening case strategy. It does not emit new STEP/STL, alter native source, register parts or mark anything purchasable. Separate source-generated alternate-opening cases are preferred initially. Future common keyed cartridge/blank design could make one shared case accept alternative access points, but it is not accepted in config until native wall, retention and service proofs establish spare apertures safe. Existing service plugs Sketch57/66/67/68/73 are not USB blank plugs.

Part references remain discoverable: original joined42 body TMK-1001/1002/1003 R01, native holder TMK-3001 R01, sled core/keeper TMK-3011/3012 R01, header calibration TMK-9024 R01, existing variant case IDs in selector. These are historical/source registry references, not current label/native build proof. New USB carrier, blank and distinct location-specific case revisions/IDs unallocated until catalog review. Do not silently change old case IDs or copy historic access-plug IDs.

## Next exact native gate (not executed now)
The adapter is a source-only optional exact screen to run later, when joint/CAD jobs finish, only with explicit actual source-generated native STEP inputs. Use native_preflight.py --config front-left-review.json --repo /path/to/source-checkout --artifact-root /path/to/generated-proof --input-manifest /path/to/manifest.json --execute. It verifies exact original source module Git blob identities, single selected owner stock, native input byte hash and explicit source-evidence JSON, checks valid single native inputs, physically rotates (no reflection of board electronics), clips to source Z0…23, compares native stock and ALL 42 native full V9a negatives in original order (left X/yaw mirrored, negative itself not mirrored), plus three actual source-center cutters. It only reads; no cut or export. This candidate adapter is AST/metadata tested; CAD execution and actual clearance outputs NOT tested, no geometry pass claim. Actual producer chain must be independently reviewed, not just caller-provided manifest claims. If any operation invalid/null, abort instead of accepting clearance.

Input manifest schema: exact keys schema_version=1, source_ref=a9865cd4f59451c70fafc9dae446404912346128, variant=joined42, selected_location=chosen exact ID, stock_hand=selected owner, source_evidence={path:relative JSON,sha256:actual bytes}, inputs={holder_local,selected_stock_world,full_v9a_negative_local,battery_cutter_world,reset_cutter_world,power_cutter_world}, each {path:relative .step,sha256:actual bytes}. Source evidence JSON must bind source_ref, variant, and artifact_sha256s with the exact six-role map. Files must be genuine source-generated native artifacts, not donor imports or placeholder meshes. No such input bundle supplied here: no geometry run. Original usb_mounts.py and layout_exact.py are reused unchanged at exact source blob pins.

Before actual alternate body: full current body/source seam, M4 guard, wire/marker, battery and all hardware (including actual board sled withdrawal/plug overmold and cable bend) exact native checks, original source wall preservation; source-specific support-free/bridge screen and physical port/blank coupon, actual printer tolerances. Install one actual USB port only. No PCB/electrical changes. Controller and cable remain accessible when cover removed. New port holes cannot leak into joints/supports or interfere with PCB, battery or source routes.

## Observed tests
11 lightweight regression tests pass: actual historical source audit hash binding, original default unchanged, three bounded original42 alternate location pose mappings, rear/center reject, compact distinct separate candidate, other variants preserve defaults, dual/blank/top/bottom/unknown inputs reject, catalog IDs/proposals, plan-only and invalid input rejection, actual JSON schema. Actual CLI output in evidence/*.json. Source Git blob pins independently checked against exact a9865cd tree. No CAD kernel, firmware, electronics or physical testing performed. No production activation, migration or GitHub write.
