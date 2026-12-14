# Porta John v11 — assembly and hardware review

This is a visual/engineering review package, not a printable native replacement for v10. It preserves the complete v7 reference assembly with original STEP-derived 36 regular and 6 saddle caps and both large plates. The modeled hardware includes 42 approximate MX switches and 42 approximate DUROCK sockets and a nominal nice!nano v2 on the sled. Power and reset parts are shown loose in the underside exploded view; no verified installed pose yet. No battery cell or full wiring is modeled. Existing caps use provisional Z seating datum 15 mm. The housing is the original v7 reference, not the failed v10 native housing. Some reference meshes have known defects.

Hardware references:
- https://nicekeyboards.com/nice-nano/ (nRF52840, 3.2 mm overall height)
- https://nicekeyboards.com/docs/nice-nano/pinout-schematic/ (official pinout)
- https://github.com/joric/nrfmicro/wiki/ (18 x 33 x 3.2 mm nominal nice!nano envelope)
- https://www.amazon.com/dp/B0B4W9YMGM (DUROCK MX socket, exact mechanical drawing not confirmed; 14.5 mm-class nominal envelope, contact locations from original MX cutter)
- https://www.amazon.com/dp/B09R43HCY3 (Chanzon SPDT 3 mm actuator; body and pins approximate)
- https://www.amazon.com/dp/B09R42T3CB (Chanzon tactile momentary 6 x 6, 5 mm-class body height; variant and pins need measuring)

`hardware/` contains individual GLBs. `native/` contains simple parametric Sculta hardware proxy scripts. Sculta has not been run here; the native proxies are not vendor CAD or precise fit models. The colored GLBs were generated independently with CadQuery/trimesh and rendered using VTK. The native PCB proxy omits the visual gold pad rings; all component dimensions and detailed positions are provisional except the cited nominal board envelope. Model origin is mm, z up; GLB is meters, y up. `input/` includes original capped reference GLB, firmware geometry and newly supplied FeatureScript. `tools/assemble.py` rebuilds visuals (`pip install numpy trimesh cadquery vtk`); `tools/generate-native-hardware.py` generates Sculta sources.

Example local build: `sculta eval --strict --scene --size 2048 --out nano.glb --render nano.png native/nice-nano-v2.sculta`. For next implementation, read LOCAL-AGENT-HANDOFF.md. Do not use non-strict mode as a geometry fix.
