# Macro15 controller withdrawal keep-out

Milestone 01B builds a native routing keep-out for the reference13 board and both
male machine-pin strips. Both historical battery leads fail the service check.
Detachable-board service remains blocked.

## Reproduce

From the candidate checkout, use the mission’s proof environment. The script
verifies source inputs against commit `7943b6cb7523f977fca008e6e2e74c3a9dc71219`
and requires the mission’s private review archive. Use standard Python without
optimization so the geometry assertions run.

```sh
mission="$HOME/git/ticklemykeys-swarm/overnight-2026-12-25"
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  "$mission/venv-proof/bin/python" -B cad/v22/overnight-nrf-withdrawal/replay.py \
    --archive "$HOME/Downloads/for-t3/nrf-four-strip-native-v2-review.zip" \
    --output "$mission/artifacts/01B/qa-replay"
```

Use `withdrawal-keepout.step` in Macro15 world coordinates and `replay.json` for
input hashes, component box bounds, obstacle results and export validation. The
raw STL and the section image are review artifacts. The two additional STEP
files contain the actual PCB–lead intersections at −2.5 mm.

## Motion and geometry

The model keeps X, Y and orientation fixed and translates every moving part from
world Z offset 0 to −10 mm. It uses one box around the populated reference13
board, one per male housing and one per male pin. Each extends from its
installed Z minimum minus 10 mm to its installed Z maximum, with 0.001 mm
numerical padding on all faces. Their fused native BRep contains every pose of
that rigid translation by construction. The female strips remain fixed.
Physical connector sizes, deflection, tolerances, insertion angle and the
service exit beyond −10 mm still need verification. The padding is solely for
numerical robustness.

The keep-out is one valid solid. Its bounds are approximately X [−45.001,
−26.999], Y [−88.701, −55.389], Z [−8.521, 9.481] mm and its volume is
8,375.417 mm³. The STEP re-import had zero measured signed material difference
in both directions. The raw STL has 892 triangles and passed the topology
checks, including duplicate faces.

| Historical Ø0.8 mm guard | Keep-out overlap, mm³ | PCB at −2.1 mm, mm³ | PCB at −2.5 mm, mm³ | Minimum modeled bend radius, mm |
| --- | ---: | ---: | ---: | ---: |
| B− | 15.245754 | 7.798276 | 14.808035 | 1.071 |
| Switched B+ | 7.135826 | 3.876654 | 6.689084 | 1.116 |

Both histories give zero PCB common at 0 and −10 mm. The two intermediate
native intersections establish actual modeled failure. The other three
historical insulated guards return zero positive-volume common with the
keep-out. Their installation and physical clearances remain open.

## Fixed obstacles and recovery

The review ZIP matches the mission SHA-256 manifest. Archived builders and
matching audit files are byte-identical to pinned source. Its SLED README
precedes the keeper and full-case follow-up. Each of the four archived header
groups, the frame, keeper and two M4 STEP positives matches freshly regenerated
geometry with zero measured material delta in either direction. The historical
reinforced case crop re-imports as a valid solid and its archived raw STL
repeats the pinned topology and volume audit. Fresh signed material equivalence
for the crop STEP remains open.

| Fixed item | Keep-out overlap, mm³ |
| --- | ---: |
| Female housings | 18.772523 |
| Female metal | 54.737343 |
| Sled main frame | 1.775854 |
| Keeper | 0 |
| Both M4 screw positives | 0 |
| All 26 solder-tail guards | 0 |
| Historical reinforced case crop | 0.000009 |

The fixed-part numbers measure intersections with the conservative boxes.
They include box-filled mating clearance and can overstate interference with
the actual solids. The source’s separate native motion samples report zero
common with the fixed sled and local case over the sampled poses. Those samples
give discrete evidence. The 26 solder-tail guards retain the source Ø1.25 mm
diameter and Z [11.33, 12.63] mm window, above the moving keep-out.

## QA gates before routing

Recover or rebuild the same-assembly final sled-mount crop and match it to the
pinned serial mount. Include the cover in its intended service state, USB plug
and cable motion, battery and connector keep-outs, switch and reset guards,
adjacent matrix leads, solder/strip-length and strain-relief guards. The direct-board
cold case and local historical crop leave gaps in that assembled obstacle set.
This milestone stops at the routing exclusion volume and historical failures.

Preserve the source terminals and their intended contact regions. Measure the
actual insulated lead OD and bend limit, then check wire-to-obstacle and
wire-to-wire clearance with allowances for placement and flex. The source
requests 2 mm bends and clamps them to fit the current waypoints, as the two
measured historical radii show. Check that installation and service are possible
with the actual connector geometry and cover access. Require positive clearance
from the motion keep-out after tolerances. If the conservative boxes reject a
route, require a tighter geometric bound or change the route. Check reinsertion
and board handoff after the modelled stroke before advancing the assembly.
