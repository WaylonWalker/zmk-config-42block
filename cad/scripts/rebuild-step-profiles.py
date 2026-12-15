from __future__ import annotations
import argparse
import hashlib
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
from OCP.BRep import BRep_Tool
from OCP.BRepAlgoAPI import BRepAlgoAPI_Section
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.Bnd import Bnd_Box
from OCP.GCPnts import GCPnts_QuasiUniformDeflection
from OCP.IFSelect import IFSelect_RetDone
from OCP.STEPControl import STEPControl_Reader
from OCP.TopAbs import TopAbs_EDGE
from OCP.TopExp import TopExp, TopExp_Explorer
from OCP.TopoDS import TopoDS
from OCP.gp import gp_Dir, gp_Pln, gp_Pnt

ROOT = Path(__file__).resolve().parents[2]
MODELS = {
    'standard': (
        ROOT / 'cad/keycaps/reference/mx-cap-non-print.step',
        ROOT / 'cad/keycaps/native/mx-cap-standard.sculta',
        'standard_cap',
        None,
        None,
    ),
    'saddle': (
        ROOT / 'cad/keycaps/reference/mx-cap-saddle-non-print.step',
        ROOT / 'cad/keycaps/native/mx-cap-saddle.sculta',
        'saddle_cap',
        None,
        None,
    ),
    'plate-left': (
        ROOT / 'cad/reference/step/v7/porta-john-hotswap-with-plate.step',
        ROOT / 'cad/accessories/native/porta-plate-left.sculta',
        'plate_left',
        'plate-left',
        None,
    ),
    'plate-right': (
        ROOT / 'cad/reference/step/v7/porta-john-hotswap-with-plate.step',
        ROOT / 'cad/accessories/native/porta-plate-right.sculta',
        'plate_right',
        'plate-right',
        None,
    ),
    'battery-door': (
        ROOT / 'cad/accessories/reference/battery-tool.step',
        ROOT / 'cad/accessories/native/porta-battery-door.sculta',
        'battery_door',
        'Part 1',
        2,
    ),
}

parser = argparse.ArgumentParser(description='Rebuild native Sculta profiles from authoritative STEP B-reps.')
parser.add_argument('--kind', choices=sorted(MODELS), required=True)
parser.add_argument('--source', type=Path, help='override the reference STEP path')
parser.add_argument('--output', type=Path, help='override the native Sculta output path')
parser.add_argument('--allow-faceted-review', action='store_true', help='explicitly permit the deprecated stacked-extrusion output for diagnostic review only')
parser.add_argument('--layer-mm', type=float, default=0.2, help='maximum layer height in mm (default: 0.2)')
parser.add_argument('--curve-deflection-mm', type=float, default=0.04, help='STEP section curve sampling tolerance in mm')
parser.add_argument('--profile-tolerance-mm', type=float, default=0.04, help='closed-profile simplification tolerance in mm')
args = parser.parse_args()
if not args.allow_faceted_review:
    parser.error('this generator emits stacked extrude2d profiles that fail the native surface-smoothness requirement; use a loft/curved-feature reconstruction or pass --allow-faceted-review for diagnostic-only output')
default_source, default_output, final_name, root_product, root_ordinal = MODELS[args.kind]
SOURCE = args.source if args.source and args.source.is_absolute() else ROOT / args.source if args.source else default_source
OUTPUT = args.output if args.output and args.output.is_absolute() else ROOT / args.output if args.output else default_output
LAYER = args.layer_mm
CURVE_DEFLECTION = args.curve_deflection_mm
PROFILE_TOLERANCE = args.profile_tolerance_mm
if min(LAYER, CURVE_DEFLECTION, PROFILE_TOLERANCE) <= 0:
    parser.error('layer and tolerance values must be positive')

reader = STEPControl_Reader()
if reader.ReadFile(str(SOURCE)) != IFSelect_RetDone:
    raise SystemExit(f'cannot read STEP: {SOURCE}')
if root_product is None:
    reader.TransferRoots()
    shape = reader.OneShape()
else:
    shape = None
    matching_roots = 0
    for root_index in range(1, reader.NbRootsForTransfer() + 1):
        product_name = reader.RootForTransfer(root_index).Formation().OfProduct().Name().ToCString()
        if product_name == root_product:
            matching_roots += 1
            if root_ordinal is not None and matching_roots != root_ordinal:
                continue
            if not reader.TransferRoot(root_index):
                raise SystemExit(f'cannot transfer STEP product: {root_product}')
            shape = reader.Shape(reader.NbShapes())
            break
    if shape is None:
        suffix = f' occurrence {root_ordinal}' if root_ordinal is not None else ''
        raise SystemExit(f'STEP product not found: {root_product}{suffix}')
if not BRepCheck_Analyzer(shape).IsValid():
    raise SystemExit('reference STEP is not a valid B-rep')
box = Bnd_Box()
BRepBndLib.AddOptimal_s(shape, box, False, False)
zmin, zmax = box.GetZMin(), box.GetZMax()
source_sha256 = hashlib.sha256(SOURCE.read_bytes()).hexdigest()


def point(vertex):
    p = BRep_Tool.Pnt_s(vertex)
    return (p.X(), p.Y(), p.Z())


def key(p):
    return tuple(round(v, 5) for v in p)


def sample_edge(edge):
    start = point(TopExp.FirstVertex_s(edge, True))
    end = point(TopExp.LastVertex_s(edge, True))
    curve = BRepAdaptor_Curve(edge)
    algo = GCPnts_QuasiUniformDeflection(curve, CURVE_DEFLECTION)
    pts = []
    if algo.IsDone():
        pts = [(algo.Value(i).X(), algo.Value(i).Y()) for i in range(1, algo.NbPoints() + 1)]
    if not pts:
        pts = [(start[0], start[1]), (end[0], end[1])]
    d0 = math.dist(pts[0], start[:2])
    d1 = math.dist(pts[-1], end[:2])
    if d0 + d1 > math.dist(pts[0], end[:2]) + math.dist(pts[-1], start[:2]):
        pts.reverse()
    return start, end, pts


def section_loops(z):
    op = BRepAlgoAPI_Section(shape, gp_Pln(gp_Pnt(0, 0, z), gp_Dir(0, 0, 1)), True)
    exp = TopExp_Explorer(op.Shape(), TopAbs_EDGE)
    edges = []
    while exp.More():
        edges.append(TopoDS.Edge(exp.Current()))
        exp.Next()
    endpoints, samples, adjacency = [], [], defaultdict(list)
    for edge_id, edge in enumerate(edges):
        start, end, pts = sample_edge(edge)
        a, b = key(start), key(end)
        endpoints.append((a, b))
        samples.append(pts)
        adjacency[a].append(edge_id)
        adjacency[b].append(edge_id)
    degree_counts = Counter(len(adjacency[v]) for v in adjacency)
    if any(degree != 2 for degree in degree_counts):
        raise RuntimeError(f'open or branching section at z={z}: vertex degrees {degree_counts}')
    unused = set(range(len(edges)))
    loops = []
    while unused:
        first = min(unused)
        a, b = endpoints[first]
        start_key = a
        cursor = a
        poly = []
        while True:
            edge_id = next((i for i in adjacency[cursor] if i in unused), None)
            if edge_id is None:
                raise RuntimeError(f'open section loop at z={z}')
            unused.remove(edge_id)
            u, v = endpoints[edge_id]
            edge_points = samples[edge_id] if cursor == u else list(reversed(samples[edge_id]))
            if poly and edge_points and math.dist(poly[-1], edge_points[0]) < 1e-4:
                edge_points = edge_points[1:]
            poly.extend(edge_points)
            cursor = v if cursor == u else u
            if cursor == start_key:
                break
        if len(poly) > 2 and math.dist(poly[0], poly[-1]) < 1e-4:
            poly.pop()
        loops.append(poly)
    return loops


def distance_to_segment(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    den = dx * dx + dy * dy
    if den == 0:
        return math.dist(p, a)
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / den))
    return math.dist(p, (a[0] + t * dx, a[1] + t * dy))


def simplify_open(points, tol):
    if len(points) <= 2:
        return points
    index, max_distance = 0, 0.0
    for i in range(1, len(points) - 1):
        d = distance_to_segment(points[i], points[0], points[-1])
        if d > max_distance:
            index, max_distance = i, d
    if max_distance <= tol:
        return [points[0], points[-1]]
    left = simplify_open(points[:index + 1], tol)
    right = simplify_open(points[index:], tol)
    return left[:-1] + right


def simplify_closed(points, tol):
    if len(points) < 5:
        return points
    farthest = max(range(1, len(points)), key=lambda i: math.dist(points[0], points[i]))
    a = simplify_open(points[:farthest + 1], tol)
    b = simplify_open(points[farthest:] + [points[0]], tol)
    out = a[:-1] + b[:-1]
    return out if len(out) >= 3 else points


def area(poly):
    return sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly))) / 2


def inside(point, poly):
    x, y = point
    result = False
    for i, a in enumerate(poly):
        b = poly[(i + 1) % len(poly)]
        if (a[1] > y) != (b[1] > y):
            cross_x = (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]
            if x < cross_x:
                result = not result
    return result


def containment(loops):
    areas = [abs(area(loop)) for loop in loops]
    parents = [None] * len(loops)
    for i, poly in enumerate(loops):
        candidates = [j for j, other in enumerate(loops) if areas[j] > areas[i] and inside(poly[0], other)]
        if candidates:
            parents[i] = min(candidates, key=lambda j: areas[j])
    depths = []
    for i in range(len(loops)):
        d, p, seen = 0, parents[i], {i}
        while p is not None:
            if p in seen:
                raise RuntimeError('cyclic section containment')
            seen.add(p); d += 1; p = parents[p]
        depths.append(d)
    return parents, depths, areas


def nfmt(value):
    return f'{value:.5f}'.rstrip('0').rstrip('.') or '0'

lines = [
    '# Diagnostic-only faceted profile stack from the authoritative STEP B-rep.',
    f'# Reference: {SOURCE.relative_to(ROOT) if SOURCE.is_relative_to(ROOT) else SOURCE}',
    f'# STEP SHA-256: {source_sha256}',
    f'# Sampling: layer={LAYER:g} mm, curve={CURVE_DEFLECTION:g} mm, profile={PROFILE_TOLERANCE:g} mm.',
    '# NOT ACCEPTED as final native geometry: stacked extrude2d sections fail smoothness and normal-continuity review.',
]
layer_reports = []
index = 0
z0 = zmin
while z0 < zmax - 1e-9:
    z1 = min(z0 + LAYER, zmax)
    zm = (z0 + z1) / 2
    attempts = [zm]
    for fraction in (0.05, 0.1, 0.2, 0.3, 0.4):
        attempts.extend((zm - (z1 - z0) * fraction, zm + (z1 - z0) * fraction))
    sample_z = None
    last_error = None
    for candidate_z in attempts:
        if not z0 < candidate_z < z1:
            continue
        try:
            loops = section_loops(candidate_z)
            if loops:
                sample_z = candidate_z
                break
        except RuntimeError as exc:
            last_error = exc
    if sample_z is None:
        raise RuntimeError(f'could not find a closed section in [{z0},{z1}]: {last_error}')
    loops = [simplify_closed(loop, PROFILE_TOLERANCE) for loop in loops]
    if loops:
        parents, depths, areas = containment(loops)
        material_loops = [i for i, depth in enumerate(depths) if depth % 2 == 0]
        layer_parts = []
        for i in material_loops:
            outer = loops[i]
            holes = [loops[j] for j, parent in enumerate(parents) if parent == i and depths[j] == depths[i] + 1]
            if len(holes) > 32:
                raise RuntimeError(f'{args.kind} section z={sample_z:.5f} has {len(holes)} holes; Sculta extrude2d limit is 32')
            var = f'_cap_layer_{index}_part_{len(layer_parts)}'
            poly = lambda loop: '[' + ','.join(f'({nfmt(x)},{nfmt(y)})' for x, y in loop) + ']'
            hole_text = ','.join(poly(hole) for hole in holes)
            lines.append(f'{var} = extrude2d({poly(outer)},{nfmt(z0)},{nfmt(z1)},holes=[{hole_text}])')
            layer_parts.append(var)
        if layer_parts:
            layer_name = f'_cap_layer_{index}'
            expr = layer_parts[0]
            for part in layer_parts[1:]:
                expr += f' | union({part})'
            lines.append(f'{layer_name} = {expr}')
            if index == 0:
                lines.append(f'_cap_body_{index} = {layer_name}')
            else:
                lines.append(f'_cap_body_{index} = _cap_body_{index - 1} | union({layer_name})')
            index += 1
        layer_reports.append((round(sample_z, 4), len(loops), len(material_loops), max((len(poly) for poly in loops), default=0)))
    z0 = z1
if index == 0:
    raise SystemExit('no section loops found')
lines.append(f'{final_name} = _cap_body_{index - 1}')
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text('\n'.join(lines) + '\n')
report = {
    'profile': args.kind,
    'reference_root_product': root_product,
    'reference_root_occurrence': root_ordinal,
    'reference_step': str(SOURCE.relative_to(ROOT) if SOURCE.is_relative_to(ROOT) else SOURCE),
    'reference_step_sha256': source_sha256,
    'reference_brep_valid': True,
    'native_sculta': str(OUTPUT.relative_to(ROOT) if OUTPUT.is_relative_to(ROOT) else OUTPUT),
    'sampling_mm': {
        'maximum_layer_height': LAYER,
        'curve_deflection': CURVE_DEFLECTION,
        'profile_simplification': PROFILE_TOLERANCE,
    },
    'reference_bounds_mm': [box.GetXMin(), box.GetYMin(), zmin, box.GetXMax(), box.GetYMax(), zmax],
    'section_layers': index,
    'max_section_loops': max(x[1] for x in layer_reports),
    'max_disjoint_material_profiles': max(x[2] for x in layer_reports),
    'max_profile_points': max(x[3] for x in layer_reports),
    'sampled_sections': [
        {'z_mm': z, 'loops': loop_count, 'material_profiles': material_count, 'max_points': points}
        for z, loop_count, material_count, points in layer_reports
    ],
    'strict_geometry': 'NOT_RUN_BY_PROFILE_GENERATOR',
    'dimensional_accuracy': 'NOT_RUN_BY_PROFILE_GENERATOR',
    'surface_smoothness': 'FAIL: repeated extrude2d profile stack; diagnostic only',
    'surface_normal_continuity': 'NOT_RUN_BY_PROFILE_GENERATOR',
    'physical_fit': 'NOT_TESTED',
}
report_path = OUTPUT.with_suffix('.report.json')
report_path.write_text(json.dumps(report, indent=2) + '\n')
print(f'Wrote {OUTPUT.relative_to(ROOT)} and {report_path.relative_to(ROOT)}: {index} layers, {len(lines)} Sculta lines')
print('first/last layer, loop counts, material counts, max profile points:', layer_reports[0], layer_reports[-1], max(x[1] for x in layer_reports), max(x[2] for x in layer_reports), max(x[3] for x in layer_reports))
print('reference bounds mm:', (box.GetXMin(), box.GetYMin(), zmin, box.GetXMax(), box.GetYMax(), zmax))
