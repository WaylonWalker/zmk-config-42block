# Jost native inlay calibration — three keycaps

This is a **physical test**, not a production keycap set. All three caps have true native curved inlays; the shell and legends are separate CAD solids, not projected text. The included generic 3MF holds them together as three component assemblies. It has no Bambu/AMS preset, extrusion profile or G-code. Display colors are suggestions only.

## Print

1. Open `Jost-native-three-cap-calibration.3mf` in Bambu Studio. Keep each cap and all its inlays as one object with separate parts; do not auto-arrange the color parts separately. The original CAD orientation is kept, translated to place each cap on Z=0.
2. Assign actual AMS colors to the dark cap, ivory, teal and amber parts. If the generic 3MF importer ignores material colors, use the files in each `individual/` folder: import all its STLs simultaneously as a single object with multiple parts, preserve their relative native placement, assign colors, and put the three assemblies on the bed.
3. Start with your normal keycap filament and nozzle/profile. Preview individual layers to verify that the thin inlay sections and enclosed stem geometry really slice; no physical support-free or nozzle-flow claim has been made. The custom geometric icons pass both .4 mm and .2 mm projected geometric screens; the small Jost text may look better with .2 mm. The inlays are nominally 0.32 mm deep. Use the same compatible material family across all colors.
4. Print the test only, inspect small legends, and try a spare MX stem. Never force a cap. Check cross fit, stem retention, travel, top color legibility and any unwanted seams/gaps. Let the parts cool first.

## Contents

- Tab icon: two native colors, regular cap.
- J / Backspace icon / 4: dark plus three native legend colors; regular cap.
- Alt / Tab icons: saddle cap, dark plus ivory and teal.
- Individual source-derived native STEP and STL shapes, actual raw audit JSON, and a manifest with source hashes. Each source mesh preserved its expected closed component count and zero degenerate/boundary/nonmanifold/winding defects. The 3MF conversion independently checked every ordered triangle coordinate against the original source STL float32 values; assembly translations alone place caps on the print plane.

The full 42-key legend kit is still being generated and is not represented by this three-cap calibration print.
