# Jost Bold source-native legends (bounded checkpoint)
Selected exact original Jost 700 font SHA documented; retain the original file. Jost includes overlapping vector contours that invalidate direct kernel font extrusion. Use fontTools with skia-pathops to combine font filled contours before exact native text extrusion. Source and derivative SHA, glyph mask comparison and sample native Tab audit are included. At 1000px size all tested label widths identical, worst foreground mask IoU 0.9981; minor TrueType contour coordinate quantization noted. This is legitimate actual vector fill normalization, no raster tracing, font substitution, or STL edit. No derived TTF is tracked.
 
The Tab is actual native cap conformal .32mm recess/inlay and raw topology pass; both .4 and .2 projected nozzle component preservation pass; physical printing not certified. Remaining 41 generation uses exact ZMK map and per-key signed material/raw/nozzle gates. Use previous source cache proof and actual generated standard/saddle native BRep assets; never downloaded originals.
 
Regenerate from source in keycap legend sibling layout:
- Install fontTools, skia-pathops, CadQuery, NumPy, SciPy.
- Supply actual Jost_700Bold.ttf whose SHA matches the manifest.
- `python normalize_jost_for_cad.py --font Jost_700Bold.ttf --map legends-map.json --out generated/Jost-vector-union.ttf`
- `python all_legend_jost_batch.py --font-file generated/Jost-vector-union.ttf 0 7 37`
All 42 positions by omitting position arguments. For source map/cap proof dependencies, see the prior native keycap legend checkpoint.
