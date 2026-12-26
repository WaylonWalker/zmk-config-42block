# Macro15 removable controller: stationary matrix route margin V2

> **Electrical release blocker:** The geometry is a reference route, not an approved
> battery hookup. [The nice!nano manufacturer](https://nicekeyboards.com/docs/nice-nano/getting-started/)
> says not to install sockets or headers on its B+ and B− pins; RAW/GND are
> the respective equivalents on that genuine board. An nRF52840 clone may
> differ. Identify the actual board and verify its manufacturer-approved
> polarized battery connection, pinout, and polarity before connecting power.
> Keep the battery disconnected during controller/socket fitting and continuity checks.

Eight mechanically modeled main conductors from the original source bus /
manifold axes to actual stationary female terminal positions of the source
13-position nice!nano reference model. The revised two battery leads and
reset paths are kept outside the controller's full continuous withdrawal
volume. No key seat, V9a negative, .05 topology marker, case, hardware or
existing source guide geometry is changed.

## Electrical identity from T3

The committed calibration overlay defines col2row scanning and exact logical
GPIO mapping: C1–C5 are D2–D6; R1–R3 are D16, D10 and D8. Physical tail
centers match the source reference13 pinmap and fixed native 26-tail geometry.
Actual purchased controller and strip positions remain a mechanical
assumption; verify the silkscreen and continuity before connecting power.

| Wire | GPIO | Pin | Bare bus mm | Flexible lead mm | Main total mm | Minimum modeled bend radius mm |
|---|---|---|---:|---:|---:|---:|
| R1 front | P0.10 | D16 | 102.10 | 106.88 | 208.98 | 1.566 |
| R2 middle | P0.09 | D10 | 102.15 | 123.38 | 225.53 | 1.296 |
| R3 rear | P1.04 | D8 | 102.19 | 124.74 | 226.93 | 1.161 |
| C1 left | P0.17 | D2 | 62.26 | 68.15 | 130.41 | 1.026 |
| C2 | P0.20 | D3 | 62.46 | 83.22 | 145.67 | 1.026 |
| C3 | P0.22 | D4 | 62.59 | 99.05 | 161.64 | 1.431 |
| C4 | P0.24 | D5 | 62.68 | 115.56 | 178.25 | 1.530 |
| C5 right | P1.00 | D6 | 62.74 | 131.28 | 194.03 | 1.071 |

Length is actual native centerline, excluding cut/trim slack, solder blob and
individual diode leads. Use owner-confirmed 24 AWG dead-soft bare copper
(nominal .511mm) for source buses, and 30 AWG flexible silicone insulated
jumpers (assumed .7mm jacket OD, nominal .255mm core). Mechanical guard OD
.8mm and splice collar .9mm. Requested modeled bend 1.6mm; some local source
turns are smaller as shown, still >1mm. Actual wire OD and bend/strain
allowance need physical verification. Do not apply power to a guessed clone.

The three dotted row branch lines in the plan are 15 source physical diode
access guards only. They are not electrically shorted copper row-to-switch
branches. Use the confirmed 1N4148 with black-banded cathode toward row;
actual socket terminal and glass diode fit still requires physical testing.

## Assembly order concept

Keep battery disconnected and USB unplugged for wiring and mechanical
service. Wire the female sled strips outside the case before installing them,
so access to wire tails is not dependent on an unproven in-case soldering
iron approach. Route in the existing source manifold:

1. R1 to right D16 tail, diagonal transition to x−24.1.
2. R2 to right D10 tail, shallow pre-entry shift from x−26.3 to −26.1, then elevated transition to x−24.7.
3. R3 to left D8 tail, shallow pre-entry shift from x−45.6 to −45.8, then elevated transition to x−47.
4. C1 to left D2 tail, diagonal low transition to x−46.7 before rising.
5. C2 to left D3 tail, same x−46.7 riser at its distinct y.
6. C3 to left D4 tail, diagonal low transition to x−47.6 (original straight
   riser collided with C2 by .02452mm³ and was rejected).
7. C4 to left D5 tail using original x−48 lane.
8. C5 to left D6 tail using original x−46.8 lane.

These are native geometry candidates, not arbitrary airwires. Centreline
route lengths above are finished positions; cut extra flexible wire for
solder/trim only and verify strain relief without leaving excess in the
withdrawal path. The stationary female wires do not travel with the PCB.
The corrected B− crosses high at z12/Y−70.63; C1/C2 rise inward of that
high side lane. Use the native plan and section to see the separate routing
heights. Keep each conductor isolated; do not convert diode paths into
copper shorts. Verify continuity and diode polarity before USB-only
calibration; battery last.

## Reproduce

Run in the source checkout pinned by source-sha256.json, with actual
source-native Macro15 cold output for commit 7943b6c and verified
removable-controller withdrawal route output. No donor geometry is used
and none of the private binary review data is included. The preceding
withdrawal proof separately hashes its original review ZIP and cold source
native STEP; the field crop script checks actual cold source case SHA.

    export SOURCE_CHECKOUT=/path/to/checkout
    export COLD_OUTPUT=/path/to/cold-native-output
    export WITHDRAWAL_OUTPUT=/path/to/verified-withdrawal-output
    export MATRIX_PROOF_OUTPUT=/path/to/private-matrix-output
    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    python prepare_full.py
    python field_crop.py
    python field_audit.py
    python audit_assembly.py
    python render_native.py

The source overlay and previous direct-board route prefixes are pinned and
unchanged. Native geometry operates on local source mesh/STEP review
outputs, not an original Onshape export or a guessed PCB layout.

### Mechanical pair check

Three exact BRep binary partitions of complete eight-net mechanical guard
sets (main path, splice, 15 diode-access witnesses, stationary terminal core)
cover every one of the 28 distinct matrix net pairs. All three measured
zero overlap. Five additional full matrix-versus-power grouped exact BRep
intersections cover all 40 matrix/power and reset pairs; all zero. This
partition check is equivalent to covering every distinct pair for a zero
volume result, without 68 redundant individual boolean operations.

The efficient independent replay can be run via the following instead of
the slower per-net assembly replay:

    python audit_groups.py
    python audit_static_groups.py
    python audit_contacts_fast.py

### Actual static and service checks

All eight complete source main/splice/diode-access guard sets have zero
intersection with both non-equivalent historical and regenerated source case
service crops, actual cold key field, the entire continuous populated PCB
and male-strip withdrawal keepout, stationary frame/keeper and female
strips, all 26 solder-tail keepout guards, cover/door, pouch/clearance,
reset/power holder positives, and retaining screws. Exact zero-intersection
group results cover every net and every listed obstacle.

Minimum modeled withdrawal guard clearances in order R1/R2/R3/C1/C2/C3/C4/C5
are 1.499/.50050/.399/1.299/1.299/2.1213/2.1213/1.399 mm. The middle/rear row low lanes were improved by a local 0.2 mm shift each outside the PCB entrance. Actual flex, manufacturing tolerances and wire restraint are not yet measured. Original baseline checkpoint is preserved separately. Both changed contact proxies are exactly unchanged in signed native material.

All eight bare core contact proxies touch only their intended modeled
female metal (overlap .0139188 mm³ each); all adjacent tail metal and
intended-metal contact outside the corresponding source tail guard are zero.
These are nominal geometric contact proxies, never electrical continuity
or solder-joint certification.

The final independent collective contact guard test also measured zero
against every other fixed obstacle: continuous withdrawal, both native
local case variants, frame/keeper/female housing/PCB and male parts,
measured pack/clearance/reset/power holders, cover/door/screws. Only the
intended female metal is contacted. Reproduce this via
contacts_metal_only.py and audit_contact_static_groups.py.

V2 actual full native guard distances (not merely tail-only screening):
R2 0.500496 mm, up from 0.302302 mm; R3 0.399000 mm, up from 0.199000 mm.
All six fixed-obstacle groups, all eight exact field guards, and all 68
pair coverage intersections reverified zero. Both changed nominal bare
terminal contact STEP solids have zero signed material differences in both
directions, so all eight previously verified intended-metal and contact-other
obstacle checks remain applicable. Minimum modeled bend radius is unchanged.
Physical wire restraint, solder access, actual diode termination and
purchased strip/board fit still need direct testing.
