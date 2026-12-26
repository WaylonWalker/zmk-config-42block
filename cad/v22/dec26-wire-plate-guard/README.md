# Dec 26 — actual native service plate vs source wire guard classification

Exact native BRep static collision audit of actual native broad M4 service plates (2+3 positive boss components) against **66** source/proposed wire and previously proved rail guard shapes. All 66 guard volumes have 0mm³ positive overlap on both actual plates. Source user wire OD1mm plus .15mm/side allowance, proposed low row Z=.65 / upper thumb columns Z=1.95. Includes 8 thumb row/column guards, 12 previous native source-proven continuous regular column rail guides (radius .8), 6 regular trunk plus 36 branch guard solids, 4 center source return guards. Actual native positive plate BRep z≥0 components tested for nominal above-floor guards, full plate BRep for any below-floor guard. No original geometry involved, no actual plate modified.

This is static native clearance proof with actual service plate BReps, not actual electrically verified terminals, cable bending, solder, physical print, complete left CAD, or assembly installation. Left regular source projected wire guard for incomplete left rows is a source geometry placement candidate. Source thumb R4 historical target not universal; see `../dec26-thumb-stacked-right` for actual native bend audit.

Portable QC requires prior generated actual native plates and prior source-generated native column rail guard STEP files. No generated binaries stored here. Supply explicit local paths to native inputs, not original references:

```
python -m unittest test_wire_plate_report.py
python wiring-native/source_wire_plate_guard.py --plate /path/to/native-plate0.step --plate /path/to/native-plate1.step --left-native-rail-guards /path/to/native-left-rail-guards.step --right-native-rail-guards /path/to/native-right-rail-guards.step --out /tmp/wire-plate-qc
```
