#!/usr/bin/env python3
"""Locate tagged extrusions in the saved A1 G-code and source coordinate frame."""

import argparse
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile


HERE = Path(__file__).resolve().parent
PARTS = ('right', 'center', 'power-holder')
TAGS = {'Floating vertical shell', 'Bridge', 'Overhang wall'}
PARAMETER = re.compile(r'([XYZE])(-?(?:\d+(?:\.\d*)?|\.\d+))')


def translation(archive):
    model = ET.fromstring(archive.read('3D/3dmodel.model'))
    items = [element for element in model.iter() if element.tag.endswith('}item')]
    if len(items) != 1:
        raise ValueError('expected one build item')
    transform = list(map(float, items[0].attrib['transform'].split()))
    if transform[:9] != [1, 0, 0, 0, 1, 0, 0, 0, 1]:
        raise ValueError('expected translation-only source-to-plate pose')
    return transform[9:]


def layer_bounds(lines):
    height = None
    layer = None
    feature = None
    relative_extrusion = False
    position = {}
    rows = {}
    for line_number, line in enumerate(lines, 1):
        if line.startswith('; Z_HEIGHT:'):
            height = float(line.split(':', 1)[1])
            feature = None
            layer = None
        elif line.startswith('; layer num/total_layer_count:'):
            layer = int(line.split(':', 1)[1].split('/', 1)[0])
        elif line.startswith('; FEATURE:'):
            feature = line.split(':', 1)[1].strip()
        command = line.partition(';')[0].strip()
        operation = command.partition(' ')[0]
        if operation in ('M82', 'M83'):
            relative_extrusion = operation == 'M83'
        if operation not in ('G0', 'G1', 'G2', 'G3'):
            continue
        values = dict((axis, float(value)) for axis, value in PARAMETER.findall(command))
        start = position.copy()
        position.update((axis, values[axis]) for axis in ('X', 'Y') if axis in values)
        if feature not in TAGS or layer is None or values.get('E', 0) <= 0 or not ('X' in values or 'Y' in values):
            continue
        if not relative_extrusion or height is None or set(start) != {'X', 'Y'}:
            raise ValueError(f'unexpected G-code motion mode at line {line_number}')
        row = rows.setdefault(layer, {'layer': layer, 'plate_z_mm': height, 'features': {}})
        point_bounds = row['features'].setdefault(feature, {'x_min': float('inf'), 'x_max': float('-inf'),
                     'y_min': float('inf'), 'y_max': float('-inf'), 'segments': 0, 'arc_segments': 0,
                     'first_gcode_line': line_number, 'last_gcode_line': line_number})
        for axis in ('X', 'Y'):
            lo, hi = f'{axis.lower()}_min', f'{axis.lower()}_max'
            point_bounds[lo] = min(point_bounds[lo], start[axis], position[axis])
            point_bounds[hi] = max(point_bounds[hi], start[axis], position[axis])
        point_bounds['segments'] += 1
        point_bounds['arc_segments'] += operation in ('G2', 'G3')
        point_bounds['last_gcode_line'] = line_number
    return list(rows.values())


def inspect(part):
    with zipfile.ZipFile(part) as archive:
        offset = translation(archive)
        settings = json.loads(archive.read('Metadata/project_settings.config'))
        if settings['enable_support'] != '0' or settings['printable_area'] != ['0x0', '256x0', '256x256', '0x256']:
            raise ValueError('expected corrected A1 bed geometry with supports disabled')
        layers = layer_bounds(line.decode() for line in archive.open('Metadata/plate_1.gcode'))
    for layer in layers:
        layer['source_z_mm'] = round(layer['plate_z_mm'] - offset[2], 5)
        for feature in layer['features'].values():
            feature['source_xy_mm'] = [round(feature[key] - delta, 5) for key, delta in
                                       zip(('x_min','y_min','x_max','y_max'), offset[:2] * 2)]
    return {'support_enabled': False, 'source_to_plate_translation_mm': offset, 'tagged_layers': layers}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('slices', type=Path, nargs='?', default=Path('/tmp/portajohn-e97-replay-final'))
    parser.add_argument('--out', type=Path, default=HERE / 'evidence' / 'per-layer-toolpaths.json')
    args = parser.parse_args()
    report = {'note': 'Tagged extrusion endpoint envelopes, with source translation removed. Arc extrema and exact warning geometry are outside this evidence.',
              'parts': {part: inspect(args.slices / f'{part}.3mf') for part in PARTS}}
    args.out.write_text(json.dumps(report, indent=2) + '\n')


if __name__ == '__main__':
    main()
