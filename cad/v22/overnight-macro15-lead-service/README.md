# Macro15 fixed power-lead service diagnostic

The historical B− and switched B+ approaches fail the 01B controller withdrawal check. Both retained egress segments clear the keep-out, and the nominal stripped contacts stay on their intended female tails. At the battery exit the Ø0.8 mm B− and battery-positive feed guards touch with zero common volume. The modeled Ø0.7 mm jackets leave 0.10 mm between them. Actual jacket diameter and the installed clearance budget are open.

## Replay

Run from this checkout using the existing CadQuery proof environment and the clean 01B replay directory. The program checks recovery-source bytes against `c7b7267`, verifies the replay's input and STEP hashes, and checks the actual shape intersections. It writes a JSON report, a section drawing, and separate STEP witnesses to the private output directory.

```sh
mission="$HOME/git/ticklemykeys-swarm/overnight-2026-12-25"
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 90s \
  "$mission/venv-proof/bin/python" -B cad/v22/overnight-macro15-lead-service/check.py \
  --verified-replay "$mission/artifacts/candidate-review/nrf-git" \
  --output "$mission/artifacts/05B/replay"
```

## Fixed route interface

The diagnostic bounds are X −60 to −20, Y −97 to −38, and Z −10 to 18 mm in the native Macro15 frame. Each port is a section through a straight part of the existing filleted sweep at X = −20 mm. The diagnostic preserves the source sweep on the positive-X side, including each egress terminal. Preserve the port center and tangent as a continuous wire passes through this interface.

| Lead | Port center XYZ, mm | Unit tangent toward egress | Retained terminal XYZ, mm | Female contact center XYZ, mm |
| --- | --- | --- | --- | --- |
| B− | (−20, −70.60, 0.52941) | (0.999983, 0, 0.005882) | (−11.25, −65.50, 1.20) | (−43.62, −87.14, 12.00) |
| Switched B+ | (−20, −76.10, 0.55000) | (1, 0, 0) | (30.00, −80.00, 6.00) | (−28.38, −87.14, 12.00) |

The source tail reservations are Ø1.25 × 1.30 mm about Z 11.98 mm, over the Z 10.53 to 13.33 mm female tails. The wire source puts its Ø0.255 mm stripped proxies at Z 12.00 mm, with 0.80 mm of exposed conductor from the jacket end to the pin axis. Each power contact has 0.013919 mm³ common material with its assigned female pin, zero outside the reservation, and 1.7875 mm to the next reservation. Actual female pin identities and solder dimensions require bench verification.

| Historical approach | Ø0.8 mm guard common with keep-out, mm³ | Ø0.7 mm jacket common with keep-out, mm³ | Retained Ø0.8 mm guard gap to keep-out, mm |
| --- | ---: | ---: | ---: |
| B− | 15.245754 | 11.672530 | 6.999000 |
| Switched B+ | 7.135826 | 5.463367 | 6.999000 |

The retained egress and stripped-contact proxies have zero common volume with the conservative 01B sweep for straight −Z withdrawal from 0 to −10 mm. The historical approaches demonstrate the opposite at PCB offsets −2.1 and −2.5 mm. Those sampled PCB tests complement the continuous conservative box test. The exact arithmetic gates use 1e−6 mm³ for zero common volume, 5e−4 mm³ for replayed volumes, and 1e−6 mm for numeric comparisons. The fixture's case obstacle is the historical native crop. Both native pilots and insert rings pass the local mount checks against that crop. The archived serial-mount audit reports zero signed differences to the corresponding full-case crop.

## Evidence needed to route

The serial mount uses M4 axes at (−47, −48.9) and (−25, −48.9) mm, screw seat Z 5.35 mm and insert start Z 8 mm. The original-profile cover used by the harness and the positive-capture cover used by the local sled fit have separate source paths. The cover panel sits at Z −2 to 0 mm, with the capture variant retaining the reset locator at (−5, −80.5) mm. Identify the installed variant and provide matching serial-case, cover, door, fastener, holder and wiring crops, plus the actual cover, board and USB plug/cable service poses and tool access. Include pack and switch occupancy and local matrix/insulation reservations.

For the preserved battery pair, measure maximum finished jacket diameter, center spacing and deflection at the egress. That joint measurement determines whether the modeled 0.10 mm jacket gap leaves positive working clearance. Supply actual solder envelopes, minimum bend radius, retained slack and fixture/hardware tolerances before evaluating one replacement approach through the fixed ports. Gate that approach on zero common volume and positive residual clearance after the size, pose and motion allowances, with the only conductive contact inside the intended female tail reservation.
