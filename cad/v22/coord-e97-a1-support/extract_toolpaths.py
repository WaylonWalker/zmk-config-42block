#!/usr/bin/env python3
"""Extract per-feature G-code coordinate envelopes from the pinned A1 3MFs."""
from pathlib import Path
import json, re, zipfile

ROOT = Path('/tmp/portajohn-e97-replay-final')
PARTS = ('right', 'center', 'power-holder')
coord = re.compile(r'([XYZE])(-?\d+(?:\.\d+)?)')
report = {'source': str(ROOT), 'note': 'G-code feature tags and extruder-coordinate envelopes; not a slicer warning-location API or physical failure proof.', 'parts': {}}
for part in PARTS:
    with zipfile.ZipFile(ROOT / f'{part}.3mf') as zf:
        lines = zf.read('Metadata/plate_1.gcode').decode('utf-8', errors='replace').splitlines()
    layer = None; z = None; feature = None; rows = {}
    for n, line in enumerate(lines, 1):
        if line.startswith('; layer num/'): layer = line.partition('/')[2].strip()
        elif line.startswith('; Z:'):
            try: z = float(line.partition(':')[2])
            except ValueError: pass
        elif line.startswith('; FEATURE:'): feature = line.partition(':')[2].strip()
        elif line.startswith('G1') and feature and ('Floating' in feature or feature in ('Bridge','Overhang wall')):
            vals = dict((a, float(b)) for a,b in coord.findall(line))
            if 'X' not in vals or 'Y' not in vals: continue
            key = f'{layer}@{z}'
            row = rows.setdefault(key, {'layer': layer, 'z_mm': z, 'features': {}})
            box = row['features'].setdefault(feature, {'x_min': vals['X'], 'x_max': vals['X'], 'y_min': vals['Y'], 'y_max': vals['Y'], 'gcode_line_count': 0, 'first_gcode_line': n, 'last_gcode_line': n})
            box['x_min'] = min(box['x_min'], vals['X']); box['x_max'] = max(box['x_max'], vals['X'])
            box['y_min'] = min(box['y_min'], vals['Y']); box['y_max'] = max(box['y_max'], vals['Y'])
            box['gcode_line_count'] += 1; box['last_gcode_line'] = n
    report['parts'][part] = {'support_enabled': False, 'tagged_layers': list(rows.values())}
out = Path(__file__).with_name('evidence'); out.mkdir(exist_ok=True)
(out / 'per-layer-toolpaths.json').write_text(json.dumps(report, indent=2) + '\n')
print(out / 'per-layer-toolpaths.json')
