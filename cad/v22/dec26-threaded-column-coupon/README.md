# Threaded-column two-key A/B calibration

Start with **column-thread-1.5mm.stl**. Compare the tighter 1.2 mm version only after threading is confirmed. Each coupon is 30 × 53 × 10.1 mm, with two original source-native V9a MX negatives spaced 19 mm apart. The column trace is a straight internal teardrop conduit with flared mouths at both ends and accessible solder windows at both keys. The unchanged exposed row channel crosses below it.

## First print and fit

1. Print flat with the underside at Z=0 using your usual original-keyboard material/layer settings. Try support-off first; the new tunnel has a 45° roof and no blind turns. This is a design intent, not a slicer/physical guarantee. The original native seat bridges are preserved.
2. Straighten a piece of your 24 AWG dead-soft copper (nominal bare diameter 0.511 mm), leaving enough extra length to grip it at the outlet. Thread it through either flared opening; it should exit the other end without forcing.
3. Check both underside windows expose the same continuous copper. Confirm both original switches and hot-swap sockets fit without altering or enlarging any original internal retention geometry. Original Ø0.05 mm slicer topology marker is unchanged.
4. Try a short local copper tap from the threaded line to each actual hot-swap terminal. The CAD verifies access to the existing native socket void, but the estimated terminal position has **0.281 mm³ of material interference**, so exact fork/short tap fit and solder clearance are not verified. Please photograph or measure actual fit. Do not drill out the original pocket to make the model appear successful.
5. Check actual 1N4148 diode/row access from the underside and confirm no short between row and column before applying power. The design preserves the source row and branch routes. Electrical and solder assembly need physical testing.

Both native bodies are valid single solids; their raw STL checks pass with no duplicate/degenerate/boundary/nonmanifold/winding defects. The full continuous nominal copper and conservative Ø0.8 mm guard clear the CAD body; row and branch guards do not touch the column. The tunnel floor sits 0.45 mm above the source row cavity roof. Nominal radial clearance around bare wire: 0.3445 mm (1.2) or 0.4945 mm (1.5). Physical print, threading, diode and socket solder fit are not yet tested.

This deliberately separate test does not change the existing keyboard or exposed route; no M4 or electronics are present on this local coupon. STEP files are included for inspection.

## Source rebuild

Python 3 with CadQuery 2.7, NumPy, and SciPy.
```sh
python source/build_threaded_coupon.py --output proof
g++ -O3 -std=c++17 source/raster.cpp -o raster
for w in 1.2 1.5; do
  (cd proof/threaded-${w}mm; ../../raster threaded-1.stl actual-nominal-24ga-wire.stl)
done
python source/render_section.py proof
```
The original committed source-negative modules are included unchanged from the source-native compact proof folder. The renderer uses only unmodified actual raw output triangles; the section overlays nominal copper and guard dimensions. No reference mesh or private photo is an input.
