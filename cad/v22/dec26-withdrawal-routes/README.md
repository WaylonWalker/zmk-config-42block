# Macro15 stationary battery wires: withdrawal route revision

> **Electrical release blocker:** The geometry is a reference route, not an approved
> battery hookup. [The nice!nano manufacturer](https://nicekeyboards.com/docs/nice-nano/getting-started/)
> says not to install sockets or headers on its B+ and B− pins; RAW/GND are
> the respective equivalents on that genuine board. An nRF52840 clone may
> differ. Identify the actual board and verify its manufacturer-approved
> polarized battery connection, pinout, and polarity before connecting power.
> Keep the battery disconnected during controller/socket fitting and continuity checks.

This is a bounded source-native **routing** successor, not a finished keyboard
or modified case. Both previously proven static routes hit the removable PCB
during its downward service stroke. The replacement paths retain the same
battery/switch and stationary female-tail endpoints; none of the V9a key seats,
row/column paths, markers, case geometry or hardware dimensions is changed.

| Ø0.8 mm lead guard | Old continuous keepout overlap (mm³) | Old PCB at −2.5 mm (mm³) | New continuous keepout overlap (mm³) | New min keepout distance (mm) | New length (mm) | New minimum bend radius (mm) |
|---|---:|---:|---:|---:|---:|---:|
| B− | 15.245754 | 14.808035 | 0 | 2.12131 | 69.8468 | 1.746 |
| Switched B+ | 7.135826 | 6.689084 | 0 | 2.12131 | 83.8251 | 1.6158 |

B− climbs outside the right rail, crosses above the moving board at Z12
through the between-tail lane Y−70.63, and remains above the left rail until
its original B− terminal. B+ remains outside the right rail, dropping to
Z1.65 before joining its original switch approach. The shorter B− route
leaves nominal headroom from recorded 78.04 mm wire reach, but physical
connector, actual lead length and service slack remain unverified. The
100.192 mm rear bypass clears the checked geometry but was rejected for
length. Actual lead insulation OD is unknown; CAD uses .7 mm nominal and
.8 mm guard. Desired bends are 2 mm, locally limited to the measured modeled
radii above; physical bend radius and strain relief still require test.

Both revised guards clear all 26 stationary source solder-tail guards,
moving populated PCB/male strips, stationary female strips, frame/keeper,
cover/door, measured pouch+clearance, reset/power positive holder models,
and candidate retaining screws. Both clear the actual recovered historical
local case as well as the independently regenerated source-cold case service
crop plus exact serial M4 collars/pilots. In their common crop these cases
are **not equivalent**: historical minus regenerated 41.94293 mm³;
regenerated minus historical 61.99263 mm³. Both were checked, not silently
substituted. The inherited battery positive-feed guard contacts only its
original factory exit clearance envelope (0.075896 mm³), not actual pouch.
Final all-five wire pair and motion measurements are in the audit.

## Reproduction

Use CadQuery 2.7 with source input checkout at the pinned integration head
`e8297ce1485d27114a0ea70bbb0aa1aef9f64658` (unchanged source files individually
hash-verified by this proof). The private, reviewed T3 archive must match
SHA256 `a5b293ea2f72d1ce8100d325d23e252e9853b4914da191350b9a2314e03661b8`.
Use the actual 7943b6c cold source native Macro15 proof output with exact
STEP digests checked by preflight. These review inputs are not included or
published in source.

```sh
export SOURCE_CHECKOUT=/path/to/checkout
export COLD_OUTPUT=/path/to/cold-native-output
export REVIEW_ARCHIVE=/path/to/nrf-four-strip-native-v2-review.zip
export PROOF_OUTPUT=/path/to/private-proof
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python preflight.py
python final_audit.py
python render_withdrawal.py "$PROOF_OUTPUT/native"
```

## Remaining gates

Unplug USB, remove the bottom cover and disconnect battery power before
physical service. The model bounds every rigid Z−10..0 mm pose by construction;
actual travel, USB clearance and service access/handling still need a
physical fit test. Existing source reset leads retain their previous
sub-2-mm modeled bends. The eight actual removable-sled matrix guards are
not present in the recovered repository, so we cannot certify this lane
against their complete installed routing. Reserve the high crossing lane,
then integrate and replay those eight guards, lead strain relief and failure
clearances. No full-body manufacturing, electrical or real purchased connector
certification is implied.

All ten five-wire pair intersections are zero; the two inherited battery
factory-exit guard envelopes are tangent at the existing start (minimum
guard separation 0, nominal jacket gap .1 mm). The revised two battery
guards themselves are separated by 3.51966 mm; revised B+ versus RST/GND
guards 0.28432/0.300 mm. Physical routing retention and flex must respect
these guard distances.
