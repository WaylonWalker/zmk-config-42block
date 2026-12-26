# Porta John 42 exploded design review
Actual source-native part geometry and explicitly labeled purchased-part envelopes. Not a fully integrated or print-ready assembly. The manifest identifies the exact source path and SHA256 per asset. Blender renderer links native cap mesh instances, transforms only (caps z17 provisional, 36 standard plus 6 saddle). The fast engineering C++ rasterizer projects direct STL triangles with per-pixel depth; no geometry repair, redesign or decorative bevel. Exploded offsets are purely presentation displacements and do not demonstrate collision/assembly fit.

Stage inputs: original rim-chamfer full lower sides, earlier raw-clean native center (before complete seam crossover), current broad plate original screw-boss benchmark (clip pockets and M4 mounts pending), native battery door M4 local trial, native reset holder candidate and generic tactile button, original native power holder/grip and generic switch, source-native nRF positive v2 original benchmark and cavity-derived illustrative board/USB envelope (latest fit v4 separate), four direct source station M4x8 smooth screw/insert envelopes with 3mm AF hex sockets, no thread or purchased component details. Full M4 body transfer not proved. Full keyboard fit, support-free manufacturing, electrical topology, physical battery, purchased MX switches, board, wiring not asserted.

Run from this folder with sibling swarm source trees:
```
python actual_hardware.py
python prepare_scene.py --plate-left broad-plate-native/out/plate-0.step --plate-right broad-plate-native/out/plate-1.step --nrf right-controller/positive-holder/out-v2/nrf-holder-native-positioned.stl --nrf-envelopes --direct-hardware --stage 'Parts review, not integrated assembly'
g++ -O3 -std=c++17 exploded_raster.cpp -o exploded_raster
./exploded_raster full.txt staged-full-open.ppm 0.10 -1 .50 1850 1380 1
./exploded_raster hardware.txt staged-hardware.ppm 0.14 -1 .82 1500 840 1
python review_sheet.py
blender -b -t 4 --python-exit-code 1 --python studio_exploded.py
```

Part paths and parameters may be updated when each team's revised actual CAD is verified. Original reference solids never read by these generators.
