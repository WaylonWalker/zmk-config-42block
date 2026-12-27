# Underside detachable harness packaging successor

This is an additive, source-preserving CAD successor on exact engineering base
`e97e3485e274074e3a7dd338a504ae193193461f`. The checked native inputs are the
full-scope left, right, and center outputs from run `52038115222`, plus the
installed center power holder and grip meshes. The builder rechecks each input
hash against its original metadata before screening.

## Current candidate

Candidate drawing-envelope connector locations are `(-35.5, 25)` mm on the
left and `(35.5, 25)` mm on the right; both release outward along X. The
candidate ingress portals are `(−24, 25)` and `(24, 25)` mm. The former
`x=±18.5` portals are retained as rejected evidence: the independent exact OCC
screen found 10/10 left and 13/13 right `Ø1 mm` vertical jackets each
overlapped the owner-measured pack, clearance, and (left) terminal guard by
`2.866703 mm³`.

The left connector drawing-envelope candidate is `JST GHR-12V-S` with
`SM12B-GHS-TB`; the right candidate is `JST GHR-14V-S` with `SM14B-GHS-TB`.
These are provisional envelope IDs only. The exact vendor STEP was unavailable
(HTTP 403), and exact contact/crimp IDs, solder tails, board footprint,
orientation, and latch motion are not established.

Each left/right row has 10/13 candidate `Ø1.0 mm` jacket paths at `1.25 mm`
pitch. Native case stock is not cut: a separate saddle and removable keeper
hold the connector drawing envelope, and a standalone underside-open channel
contains the folded path. Exact swept jacket solids include an `R3 mm` quarter
bend and end at the existing underside opening at `z=5 mm`. The current
bounded centerline length is `15.6874 mm` from the connector's inboard
drawing-envelope face to that portal, with no added slack. Pin-to-net labels
and right pins 11–13 remain unverified candidate labels, not electrical
ownership claims.

The full carrier, keeper, connector envelope, connector release/service swept
envelopes, aggregate route envelopes, and all 23 exact swept jackets have zero
positive intersection with the owner-measured EEMB pack, clearance,
terminal, and detached plug guards. The closest route-envelope-to-battery
clearance is `1.35 mm`; portal-to-native-center distance is `1.414 mm` left and
`0.5 mm` right. Adjacent jackets have `0.25 mm` modeled surface gap. These are
CAD checks against owner-measured conservative guards, not a physical pack
qualification.

The carrier minimum designed wall/ligament is `1.0 mm`. The two provisional
keeper holes are `Ø2.2 mm`, centered at `x=±29.4625 mm`, `y=11.2 and 38.8 mm`.
That clearance is only a provisional M2 class; no screw head, thread, length,
or retention method is selected. A `1.5 mm` across-flats shaft and `Ø6 mm`
barrel are modeled for keeper access and clear the carrier/keeper and native
meshes. The previous front-joint M4 access is still blocked at its source
datums; this service candidate does not modify or claim to solve it.

The carrier's side rails stop at the connector's inboard face and extend `2 mm`
outboard. Two `1.5 × 1.2 mm` carrier ties support the strain block. Closed
clearance slots in the keeper fit those ties while leaving the keeper one
connected solid. The earlier three-solid keeper export and its exact STEP
hashes are retained in `audits/rejected-keeper-segmented-v2.json` and
`models/rejected-v2/`.

## Reproduce

From repository root:

```sh
gh run download 52038115222 -R WaylonWalker/zmk-config-42block \
  -n native-proof-left -n native-proof-right -n native-proof-center \
  -D cad/v22/coord-e97-harness-service/input-artifacts
uv run --python 3.12 --no-project \
  --with-requirements cad/v22/native-proof-ci/requirements.txt \
  python cad/v22/coord-e97-harness-service/source/build_candidate.py
uv run --python 3.12 --no-project \
  --with-requirements cad/v22/native-proof-ci/requirements.txt \
  python -m unittest discover -s cad/v22/coord-e97-harness-service -p 'test_*.py' -v
```

The builder writes the native input manifest, two carrier STEP files, two
keeper STEP files, and `audits/underside-harness-service.json`. It checks
native binary STL facets, exact native source BReps, exact owner-measured
battery guards, native tool-path bounds, continuous connector withdrawal
envelopes, and continuous per-net jacket sweeps.

## Remaining hardware gates

- Obtain the actual JST models and verify contact/crimp part numbers, board
  footprints, tail geometry, keyed pin orientation, and latch release motion.
- Confirm the row/column assignments against actual switch, socket, diode, and
  terminal ownership. No hidden contacts are inferred from the case artifact.
- Route from the `z=5 mm` portal to verified terminals and add measured wire
  slack. The current `15.6874 mm` candidate segment ends at the portal only.
- Select a retention method and exact fasteners, then verify the real head,
  thread, length, preload, and repeated service. The current holes are `Ø2.2`
  mm only.
- Check the battery, guard, terminal, and detached plug against the actual
  pilot hardware. The source battery is an owner-measured non-production
  envelope.
- Resolve existing front M4 driver obstruction with evidence before claiming
  complete serviceability; it remains blocked in the baseline source model.
- Run a physical full assembly and connector withdrawal test before release.

`audits/rejected-keeper-fit.json` and
`audits/rejected-keeper-segmented-v2.json` and
`audits/independent-battery-screen/rejected-x18_5-battery-interference.json`
retain adverse evidence. The trusted V9a directory's Git tree is unchanged
from e97 (`25728f842bb75eeb1641658d0b9f9c5162e78e01`). This workstream adds
files only under its own new directory; Dot canonical commit `a242a0c` was not
merged or cherry-picked.
