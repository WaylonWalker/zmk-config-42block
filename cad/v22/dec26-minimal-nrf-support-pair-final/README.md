# Recommended removable lightweight nRF main/lower co-print supports
Main optional new no-hole variant deliberately removes inherited support-only grip holes, not any case geometry; open ribs graspable and continuous to bed. Native1/raw1408 triangles all0, volume2771.1579mm³ vs source-informed solid8780.163 (68.44% reduction), 1.2mm ribs,6.5 pitch, .8 roof sheet, 5.3 nominal bridge/.9 edge overhang. Exact actual-case-zero conservative continuous extraction prism contains new body0, new/old actual verified .2 gap spacer material differences0/0, top pad same692.56637mm², actual roof projected area100%.
Lower support only actual native case roof bearing thin-band footprint, not full previous 55% pad; native1/raw1918 triangles all0, volume710.0542mm³ vs source-informed solid2556.7817 (72.23% reduction), 1.2 ribs,3.272949 pitch, .8 top sheet, 2.072949 nominal bridge/.9 edge. Actual roof100% over183.70944mm² top pad, new .2 gap spacer exact subset of previous actual-case-zero spacer and new body subset prior actual-zero continuous extraction prism, source case untouched.
The two support native bodies have exact mutual overlap0 and are separate from actual functional source-native right case. Preserve world coordinates for co-print, don't auto arrange/fuse. Plate-off extraction and calibrated physical .2 mm gap print coupon required; no whole-case support-free or electrical/M4 physical claim. Source original support84/90 distinct earlier source v2 support stage, optional redesigned main/lower pair here. No user reference originals or CAD/mesh binaries tracked.
Build from native actual source-generated right functional case:
```
python -m unittest test_pair.py
python build_pair.py --actual-native-right-case /path/to/right-source-access-controller-functional.step --out /tmp/recommended-pair
python audit_raw_stl.py /tmp/recommended-pair/MAIN-nrf-roof-support.stl
python audit_raw_stl.py /tmp/recommended-pair/LOWER-nrf-roof-support.stl
```
