# CAD service handoff

## Checkpoint and evidence

- Branch: `coord/portajohn-e97-cad-service`
- Exact engineering base: `e97e3485e274074e3a7dd338a504ae193193461f`
- CAD proof checkpoint parent: `48c9f1e52ce13787f73dd7ff3484592dd144f178`
- Tested payload commit: `dbfebb0e283c4b57a624a42e156c34e5d84826b7`
- Strict native audit: `audits/underside-harness-service.json`, SHA-256
  `91fa07d98bda464e493932f6fa28cd9f4d0bdedaeebdb51250fda4093c1b1510`
- Verified native input manifest:
  `native-input-manifest.json`, SHA-256
  `821d627763f31a98f4d5b9b9896387872ff2f52c570745b755066676a064eda7`
- Owner-measured battery source SHA-256:
  `d6fb5523034fc78dd0d750ff8dc59c0e3330d4434c2b968c04542f0d34e88a7c`
- Independent rejected `x=±18.5` battery screen SHA-256:
  `99715420623779621df5a23fdcafb68b2f36dc63fdfd6db938b0abdb748af40f`
- Independent `x=±24, y=25` portal-only OCC screen SHA-256:
  `2b508c3690f0b13077b1c0d8dd225adb05e0c882f5aa46d8f8783c928a0e79cf`

The native inputs are full-scope source-only left/right/center STEP, STL, and
topology proof outputs from run `52038115222`; the installed center power
holder and grip STL meshes are included. The audit verifies their manifest
hashes. Native case material change is exactly `0 mm³` removed and `0 mm³`
added: the carrier and keeper are separate solids.

## Candidate and checks

The current layout uses candidate JST `GHR-12V-S + SM12B-GHS-TB` on the left
and `GHR-14V-S + SM14B-GHS-TB` on the right. Their shapes are conservative
manufacturer-drawing envelopes, not imported vendor models. Carrier centers
are `(−35.5,25)` and `(35.5,25)` mm. Portals are `(−24,25)` and `(24,25)` mm.
Each housing releases outboard along X.

The left/right candidates have 10/13 separate `Ø1.0 mm` jacket paths at
`1.25 mm` pitch. Exact CadQuery sweeps use an `R3 mm` quarter bend and run from
the inboard connector drawing-envelope face to `z=5 mm` inside the native
underside opening. This bounded piece is `15.6874 mm` centerline length per
net and has no added slack. Adjacent jacket surfaces have `0.25 mm` modeled
clearance.

The carrier and keeper STEP files each contain one valid solid. The minimum
designed wall or ligament is `1.0 mm`. Keeper holes are `Ø2.2 mm` at
`x=±29.4625 mm`, `y=11.2/38.8 mm`. A provisional `1.5 mm` across-flats tool
shaft and `Ø6 mm` barrel fit the modeled keeper paths; both are assumptions,
not selected hardware. Carrier-to-native center contact areas are `221.35`
mm² left and `152.964395` mm² right.

The full candidate passes the exact native case/side BRep overlap screen, the
full-resolution native mesh checks, mated connector-envelope pose, continuous
`5 mm` release and `25 mm` withdrawal envelopes, and exact per-net route
sweeps. It also has zero positive OCC overlap with the source-defined EEMB
pack, clearance, terminal, and detached plug guards for the carrier, keeper,
connector envelopes, bundle/fold/portal envelopes, and all 23 swept jackets.
The closest modeled route-to-battery-clearance is `1.35 mm`; portal-to-native
center distance is `1.414214 mm` left and `0.5 mm` right.

The earlier `x=±18.5` portals remain rejected evidence: all 10 left and 13
right vertical jackets overlapped the measured pack and clearance guard by
`2.866703 mm³` apiece; left jackets also overlap the terminal guard by the
same amount. The failed keeper rail-relief iteration (`4.14 mm³` left and
`3.2324375579534745 mm³` right) and the later valid-but-three-solid keeper
iteration are preserved under `audits/` and `models/rejected-v2/`.

## Remaining measured hardware gates

- No actual JST STEP was available in the previous checkpoint (HTTP 403).
  Confirm exact housing/header variants, crimp contacts, board footprint,
  solder-tail geometry, keyed pin orientation, and latch release stroke before
  choosing a pilot connector BOM. No contact or tail part number is selected.
- Confirm actual switch, socket, diode, and terminal ownership. Pin/net labels
  in the CAD audit are candidate labels; they do not assert hidden contacts.
- Verify wire gauge and insulation OD, then route each net from the portal to
  its confirmed terminal. The `15.6874 mm` path stops at the portal and has no
  slack or installed terminal reach.
- Select the carrier retention method and exact fastener head/thread/length.
  The `Ø2.2 mm` holes are provisional M2 clearance only; no carrier-to-case
  screw or approved adhesive/strap is assigned.
- Recheck against pilot battery, terminal, plug, printed case, and installed
  wire hardware. The battery source is an owner-measured non-production model;
  the plug guard is an explicitly detached service envelope.
- The original front-joint M4 approach remains blocked at `(±57.277,−42.5,
  z=12.5..23 mm)` by the corresponding native side and center meshes. This
  candidate does not change or claim to solve that approach.
- Do the full physical assembly, connector pull/withdrawal, and repeated
  service checks before release. This is a bounded CAD successor, not a
  release-ready or physically qualified assembly.

## Protected scope

The trusted V9a tree remains byte-identical to e97 and the current checkout:
`25728f842bb75eeb1641658d0b9f9c5162e78e01`. This task's changes are confined
to `cad/v22/coord-e97-harness-service/`. Dot canonical commit
`a242a0cdf61f07d3b69b580426f8b16c69a7cf43` is not an ancestor of e97 and was
not merged or cherry-picked. The negative V9a, printed angled coupon, shared
source, side-joint, Mac-corner, palm, and single-port geometry were not edited.

## Reproduction and tests

From repository root, after retrieving run `52038115222` native-proof
artifacts into `input-artifacts/`:

```sh
uv run --python 3.12 --no-project \
  --with-requirements cad/v22/native-proof-ci/requirements.txt \
  python cad/v22/coord-e97-harness-service/source/build_candidate.py
uv run --python 3.12 --no-project \
  --with-requirements cad/v22/native-proof-ci/requirements.txt \
  python -m unittest discover -s cad/v22/coord-e97-harness-service -p 'test_*.py' -v
```

The final run completed with `overall_geometric_pass: true`; all 8 focused
unit tests passed. `git diff --check` also passed before the payload commit.
