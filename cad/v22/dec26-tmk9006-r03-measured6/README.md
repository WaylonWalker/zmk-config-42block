# TMK-9006 R03 — labeled measured 6 mm insert side
Physical-test CAD candidate, not production release. Mate with TMK-9005 R01 NOM .25 C. Existing source baseline unchanged, same M4x8, same Ø5.6 pilot entry, 7.4mm straight from insert face, 1.4mm rear clearance after measured 6mm part. Observed maximum OD 6.01mm. Full measured envelope and optional indicative step geometry not a thread specification.

Native source body original +Z bed pose. Print with support disabled, 0.4 nozzle, 0.2 layers, three walls. Keep datum faces unfiled. Heat-set insert to flush datum in side, cool fully. First register Y stop, hand-start M4x8 and tighten gradually, measure both seam ends, step and offset before/after. Do not torque against an unseated insert or assume longer screws are safe. No physical trial, slicer or torque validation claimed.

## Replay
Requires Python CadQuery 2.7, numpy, native OpenCASCADE and system DejaVu Sans Bold font matching helper audit. From this directory:
`python source/v3_measured_candidate.py --repo source-repo --helper helper --out replay`
Original witness geometry included as immutable source snapshots. Both audit JSON files specify exact gates and file SHA256. Engraving font, dimensional fit and functional guard evidence are geometric, not physical certification. Actual source helper SHA matches audit. No source private photos, no occurrence of proprietary reference geometry.
