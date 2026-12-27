#!/usr/bin/env python3
"""Reproduce exact native center and measured battery portal clearances."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile

import cadquery as cq


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCE = ROOT / 'cad/v22/dec26-measured-eemb'
CENTER_SHA = '16e6bfd0dcdd24231e0fe6eba027906f4ee975989a416c1b25855e2291e1808c'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('center_step', type=Path)
    args = parser.parse_args()
    native = args.center_step.resolve()
    with native.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    if digest != CENTER_SHA:
        parser.error('expected the pinned e97 CI center STEP')
    center = cq.importers.importStep(str(native)).val()
    assert center.isValid() and len(center.Solids()) == 1
    sys.path.insert(0, str(SOURCE))
    sys.dont_write_bytecode = True
    previous = Path.cwd()
    with tempfile.TemporaryDirectory() as work:
        try:
            os.chdir(work)
            from measured_eemb import build, position

            parts = build()
        finally:
            os.chdir(previous)
    guards = {name: position(parts[name]) for name in ('pack', 'clearance', 'terminal_guard', 'plug_guard_service')}
    report = {'baseline_center_step_sha256': digest, 'portals': {}}
    for hand, x, width in [('left', -24, 12.25), ('right', 24, 16.0)]:
        origin = (x - 0.5, 25 - width / 2, -0.1)
        fixture = cq.Solid.makeBox(1, width, 5.1, cq.Vector(*origin))
        checks = {}
        for name, shape in {'center': center, **guards}.items():
            common = shape.intersect(fixture)
            assert common.isNull() or common.isValid(), (hand, name)
            volume = sum(solid.Volume() for solid in common.Solids())
            gap = shape.distance(fixture)
            assert volume < 1e-9 and gap > 0, (hand, name, volume, gap)
            checks[name] = {'overlap_mm3': round(volume, 9), 'minimum_distance_mm': round(gap, 6)}
        report['portals'][hand] = {'min_xyz_mm': origin, 'size_xyz_mm': [1, width, 5.1], 'checks': checks}
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
