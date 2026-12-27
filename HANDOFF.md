# Porta John e97 engineering handoff

Repository `WaylonWalker/zmk-config-42block`. Keep all streams based on `e97e3485e274074e3a7dd338a504ae193193461f`. The coordination evidence checkpoint is `46f5cecc41761da895bf3349c1838a91227ec582` on `coord/portajohn-e97`. The commit containing this file can be resolved with `git rev-parse origin/coord/portajohn-e97` after fetching that branch.

| Stream | Branch | Current checkpoint and remaining work |
| --- | --- | --- |
| CAD source inventory | `coord/portajohn-e97-cad` | `44733b99ebf74674b81b62217f6b47785b125521` pins the 19 source inputs. It leaves actual harness geometry and clearances open. |
| CAD exact geometry | [`coord/portajohn-e97-cad-native`](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-cad-native) | Handoff `48c9f1e52ce13787f73dd7ff3484592dd144f178`, remote review head `3a8979cc7cdd7eba67c0215c7f6051d2f05aaf85`. Independent replay reproduced all 66 fixture records, rejecting the proposed two JST bays in uncut stock. The [separate underside harness successor](https://github.com/WaylonWalker/zmk-config-42block/blob/coord/portajohn-e97-cad-service/cad/v22/coord-e97-harness-service/HANDOFF.md) is pushed at `8426ab8e88f9852efbe124b22e3fb32bf371ab1a`. |
| Manufacturing | [`coord/portajohn-e97-manufacturing-a1`](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-manufacturing-a1) | Remote handoff `4adf4c307efb7247478597a64a60f88f209fa944`. Five exact parts sliced with the resolved 256 mm A1 profile. Estimated 347.80 g, 9 h 31 m 51 s total and $6.96 at $20/kg. Review the floating-region warnings before a prototype print. |
| Firmware | [`coord/portajohn-e97-firmware`](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-firmware) | Build and evidence payload `b0b06d187cf87edef7a7e365edd0bb91b2338b96`, handoff `ad3363f4439a92547913a5b344cbb8b4cdec63d5`, remote review head `1b69db44ba9603d98bf8cdf840e930aa05da8228`. All five product targets built. Independent DTS and UF2 hash checks passed. Simulator and physical validation remain pending. |
| Presentation | [`coord/portajohn-e97-presentation`](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-presentation) | Payload `ee8f866f478ad027fc8f05e45f1604602abb1546`, remote handoff `88eb26271e5d487748ef890416ef3e04e222441f`. Three Cycles part renders and the logical wiring SVG passed verification. Exact physical termination and installed wiring remain unverified. |

## Pilot continuation from `4821dda`

- [42-key pilot parts list and inspection plan](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-pilot/docs/portajohn-e97/pilot), remote head `be581255d643d812423121b985109dd2b647b179`. The USB-first parts allowance is $93.34–189.55, with an additional $14–36 battery stage. Wire lengths and hold items are recorded for measurement and sample purchase.
- [A1 support-off layer and placement audit](https://github.com/WaylonWalker/zmk-config-42block/blob/coord/portajohn-e97-a1-support/docs/portajohn-e97/a1-support/HANDOFF.md), remote checkpoint `7c4cddb9c56ba7cb3c79f03007c6f867b8d370c7`. Original right and center floating-shell tags begin at Z1.00 mm. Both shell flips were rejected. The exact holder X90 pose reduced bridge sections from 7 to 1.
- The underside harness alternative has a battery interference at the first proposed portal. Independent exact BRep checks found overlap of 2.866703 mm³ per jacket stub across all 23 guarded wires. [Battery overlap evidence](docs/portajohn-e97/cad-review/battery-interference.json). The case-only carrier clearance check and this battery failure represent different test conditions. A replacement portal at X=±24, Y=25 mm cleared the exact center and all measured battery guards. Its minimum modeled clearance to the battery guard is 1.35 mm. [Exact portal result](docs/portajohn-e97/cad-review/portal-occ.json) and [replay](docs/portajohn-e97/cad-review/verify_portals.py). The CAD-service branch now incorporates that portal and verifies all 23 bounded 15.6874 mm jacket sweeps, four single-solid carrier/keeper exports, and continuous drawing-envelope release and withdrawal. Actual retention, latch, solder terminals, slack, and the blocked front M4 driver path remain open.

## TickleMyKeys review package

[Film and progress handoff for Dot](https://github.com/WaylonWalker/zmk-config-42block/blob/coord/portajohn-e97-ticklemykeys/ticklemykeys/HANDOFF.md) is on `coord/portajohn-e97-ticklemykeys` at `1cfe88d06419deace8db3d26853e5f59a5059b6f`. The branch contains the 10-second exploded view, earlier proofs, editable Blender scenes, source mesh rebuild inputs, and the project archive. The film `REQUEST-TO-DOT.md` records the remaining assets and hashes.

## Verified coordination checks

- The 42-key matrix test, four catalog admission tests, seven gallery tests and two CAD source tests passed. The gallery used bundled DejaVu fonts in its test process because the Debian font path is absent on this host. CadQuery runs with Python 3.12 and the repository's pinned dependencies.
- Exact-base GitHub Actions run `52038115222` supplied the left, right and center STEP/STL. The three archive digests and all 30 part files matched. Five native printable meshes passed the raw topology audit. Each STEP body imported as one valid solid. Static intersection was 0 mm³ at each hand-to-center native pose. Connector/driver motion, cable installation and physical assembly remain separate.
- A clean local center rebuild passed native material equivalence, topology, and the included power holder/grip checks. The local holder and grip STL files match CI bytes. The center tessellation has the same triangle count and topology, with two vertex differences and up to 0.02710 mm nearest-vertex distance. Manufacturing and presentation use the exact CI input bytes.
- The historical Blender admission suite fails its first split-layout test before cap-height validation because the base lacks its staging path `split-family-slim-v2/family-specs-split.json`. The matching source JSON is tracked under `cad/v22/dec26-slim-split`. The renderer needs its exact artifact tree.
- The primary checkout contains untracked `justfile` and `post.md`. Keep integration pending and coordinate any shared-file merge with Dot. The authorized remote targets are the dedicated checkpoint branches. The feature branch and all release refs are outside this handoff.

## Reproduce

```sh
python -m unittest discover -s tests -v
python cad/v22/dec26-catalog-render-runner/test_render_catalog.py -v
uv run --python 3.12 --no-project --with-requirements cad/v22/native-proof-ci/requirements.txt \
  python -m unittest discover -s cad/v22/dec26-source-access-plugs-support -p test_source.py -v

gh run download 52038115222 -R WaylonWalker/zmk-config-42block \
  -n native-proof-left -n native-proof-right -n native-proof-center -D native-proof-e97
```

See [coordination evidence](docs/portajohn-e97/COORDINATION.md) for archive SHA-256 values, native topology results and the preflight failure details. Check the current remote checkpoint with `git ls-remote --heads origin 'refs/heads/coord/portajohn-e97*'`.
