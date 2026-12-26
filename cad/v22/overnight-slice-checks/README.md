# Native support-gap layer check

The three native co-print coupons have the same 28 mm roof opening and
4.8 mm freestanding removable support. Source gaps are 0.15, 0.20, and
0.25 mm. The coupons were built from the repository with
[the calibration rebuild](../dec26-physical-calibration-kit/rebuild_from_checkout.py)
and sliced in Bambu Studio 02.09.02.65 for the A1 0.4 mm nozzle, Bambu PLA
Basic, 3 walls, 15% sparse infill and slicer supports off. Each STL kept its
Z-up orientation and was translated as one grouped instance to the middle
of the bed.

| A1 layer height | CAD gap 0.15 mm | CAD gap 0.20 mm | CAD gap 0.25 mm |
| --- | ---: | ---: | ---: |
| 0.20 mm Standard | 0.20 mm | 0.20 mm | 0.20 mm |
| 0.12 mm Fine | 0.24 mm | 0.24 mm | 0.24 mm |
| 0.08 mm Extra Fine | 0.16 mm | 0.24 mm | 0.32 mm |

The values are layer bounds computed from the first extruding bridge moves
spanning the full opening and the last layer with extrusion inside the
central support footprint. At 0.20 mm, support ended at Z 9.80 mm and the
opening-spanning bridge was at Z 10.20 mm. At 0.12 mm, support also ended at
Z 9.80 mm and the bridge was at Z 10.16 mm. At 0.08 mm, the bridge stayed
at Z 10.12 mm and the support ended at Z 9.88, 9.80, and 9.72 mm.

Start with the 0.20 mm physical calibration plate at the planned case profile.
If comparing the three nominal gaps separately, use the 0.08 mm profile on
this fixture to test three distinct sliced gaps. Record extrusion sag, fusing,
roof damage and removal force for each. The layer calculation measures toolpath
placement. Actual extrusion shape and support removal require a bench test.

## Replay

Build the coupons with the linked calibration script. Slice each
`gap-*-coprint.stl` individually, with supports disabled, arranging it as a
single translated instance and leaving orientation disabled. Export each
sliced project as 3MF with its per-plate G-code. Run the check on one layer
profile at a time.

```bash
python3 cad/v22/overnight-slice-checks/support_gap_layers.py \
  0p15.3mf 0p2.3mf 0p25.3mf
```

The check uses Bambu Studio's per-layer height and bridge feature annotations
and requires relative extrusion and absolute XY for the object paths.
Opening spans include the anchoring moves into the surrounding material.
