# Dec 26 — native left thumb stage
Actual native left regular rows plus hand-specific stacked thumb, source-axis miter interim. Source recipe is the **same** portable both-handed editable source build from ../dec26-thumb-stacked-right; source-specific left column levels -0.1,0.4,0.9,1.9 mm. Input is prior source-generated native case from ../dec26-left-rows, never owner reference CAD. Combined native CAD cut valid one solid, removed558.2715532688308mm³, final291230.73465461796mm³. Direct raw776004 triangles/387762 vertices, all topology flags zero, one component. Exact protected seat slab z3..3.15 unchanged241.97245854685207mm³, all markers zero. Geometry support screen near-horizontal roof1452.651mm²; not a slicer or physical certificate. No original reference or generated CAD/mesh binaries tracked. Original source R1 mid-cap finish remains unsolved; electrical physical pad mapping/installation not certified.

Run from this directory:
```
python ../dec26-thumb-stacked-right/build_thumb_stacked.py --side left --input-native-case /path/to/left-all-regular-miter-all-source-floor.step --out /tmp/left-thumb-stage
python audit_raw_stl.py /tmp/left-thumb-stage/left-regular-thumb-stacked-miter.stl
python print_geometry.py /tmp/left-thumb-stage/left-regular-thumb-stacked-miter.stl /tmp/left-thumb-stage/support.json
python -m unittest test_left_thumb.py
```
