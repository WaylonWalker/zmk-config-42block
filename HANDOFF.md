# Porta John e97 engineering handoff

Repository `WaylonWalker/zmk-config-42block`. Keep all streams based on `e97e3485e274074e3a7dd338a504ae193193461f`. The coordination evidence checkpoint is `46f5cecc41761da895bf3349c1838a91227ec582` on `coord/portajohn-e97`. The commit containing this file can be resolved with `git rev-parse origin/coord/portajohn-e97` after fetching that branch.

| Stream | Branch | Current checkpoint and remaining work |
| --- | --- | --- |
| CAD source inventory | `coord/portajohn-e97-cad` | `44733b99ebf74674b81b62217f6b47785b125521` pins the 19 source inputs. It leaves actual harness geometry and clearances open. |
| CAD exact geometry | `coord/portajohn-e97-cad-native` | Luna xhigh is working with the verified exact-base STEP parts. Actual connector retention, clearance and service evidence are pending. |
| Manufacturing | [`coord/portajohn-e97-manufacturing`](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-manufacturing) | `d6ffce0d694422d849c3f8ea2d05492d882cbef2` records four slices, conditional handling estimates, and the inspection checklist. Independent review found the CLI resolved a 200 mm square plate from the sparse A1 preset, so the four numbers are preliminary and the center failed. The corrected full-profile five-part replay is underway on `coord/portajohn-e97-manufacturing-a1`. |
| Firmware | [`coord/portajohn-e97-firmware`](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-firmware) | Payload `2b45e3d98b1270756c619726ee7e0314e9149926`, remote handoff `624f9691d1461a11865773ea2471131cdb102dfe`. Five targets passed the independent matrix validation. The pinned west dependency update and compilation were pending at this checkpoint. |
| Presentation | [`coord/portajohn-e97-presentation`](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-presentation) | Payload `ee8f866f478ad027fc8f05e45f1604602abb1546`, remote handoff `88eb26271e5d487748ef890416ef3e04e222441f`. Three Cycles part renders and the logical wiring SVG passed verification. Exact physical termination and installed wiring remain unverified. |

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
