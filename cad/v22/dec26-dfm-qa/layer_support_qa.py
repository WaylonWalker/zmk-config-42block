#!/usr/bin/env python3
"""Bounded native raw-STL FDM geometry screen, derived from draw-in V2 layer_screen.py.
No mesh repair/export and no slicer or mechanical release assertion.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import math
from pathlib import Path
import struct
import sys

import numpy as np
from scipy.ndimage import distance_transform_edt, find_objects, label
import vtk
from vtk.util.numpy_support import vtk_to_numpy

EPS = 1e-8
FACET = np.dtype([('normal', '<f4', (3,)), ('vertices', '<f4', (3, 3)), ('attribute', '<u2')])
LIMITATIONS = [
    'Geometry only: occupied XY samples at layer midplanes, not extrusion, material, sag, adhesion, cooling, or slicer toolpaths.',
    'Previous-layer distance is a conservative geometric support screen; it cannot infer infill, bridge direction, or extrusion anchoring.',
    'Bridge candidate requires a straight X/Y continuous occupied run with prior-layer anchors on both ends; diagonal/other directions are not certified.',
    'Thin-core diagnostic ignores sub-feature sampled connections; it is not an exact wall thickness or structural analysis. The intentional 0.05mm witness is not enlarged or relied on as support.',
    'Bed check uses declared raw print orientation and XY translation only, nominal rectangular bed, with optional rectangular clearance margin; no rotation/arrangement, printer exclusion zones, or machine-specific G-code clearance.',
    'Native CAD feature/ligament guards, hardware fit, intentional openings, actual slicer verification and physical tests remain separate.'
]


def sha256(path: Path):
    with path.open('rb') as source:
        return hashlib.file_digest(source, 'sha256').hexdigest()


def raw_validation(path, validation_dir, expected):
    # Reuse T3 independent edge/link, zero-area, finite-normal and signed-volume audit.
    sys.path.insert(0, str(validation_dir.resolve()))
    try:
        raw = importlib.import_module('raw_check')
        if Path(raw.__file__).resolve().parent != validation_dir.resolve():
            raise ValueError('raw_check was imported from the wrong source directory')
        return raw.audit(path, expected)
    finally:
        sys.path.pop(0)


def surface_report(path, max_overhang_deg, plane_tol):
    with path.open('rb') as f:
        header = f.read(84)
    if len(header) != 84:
        raise ValueError('invalid binary STL header')
    count, = struct.unpack_from('<I', header, 80)
    if not count or path.stat().st_size != 84 + FACET.itemsize * count:
        raise ValueError('invalid binary STL size')
    mesh = np.memmap(path, mode='r', dtype=FACET, offset=84, shape=(count,))
    lo = np.full(3, np.inf)
    hi = np.full(3, -np.inf)
    for start in range(0, count, 8192):
        xyz = np.asarray(mesh['vertices'][start:start+8192], dtype=float)
        lo = np.minimum(lo, xyz.min(axis=(0, 1)))
        hi = np.maximum(hi, xyz.max(axis=(0, 1)))
    total = base = down = beyond = near_horizontal = legacy_horizontal = 0.0
    max_angle = 0.0
    worst = None
    for start in range(0, count, 8192):
        xyz = np.asarray(mesh['vertices'][start:start+8192], dtype=float)
        normal = np.cross(xyz[:,1]-xyz[:,0], xyz[:,2]-xyz[:,0])
        norm = np.linalg.norm(normal, axis=1)
        area = norm/2
        nz = np.divide(normal[:,2], norm, out=np.zeros_like(norm), where=norm>0)
        on_base = np.max(np.abs(xyz[:,:,2]-lo[2]), axis=1) <= plane_tol
        downward = (~on_base) & (nz < -EPS)
        deg = np.degrees(np.arcsin(np.clip(-nz, 0, 1)))
        total += area.sum()
        base += area[on_base & (nz < -EPS)].sum()
        down += area[downward].sum()
        beyond += area[downward & (deg > max_overhang_deg + .1)].sum()
        near_horizontal += area[downward & (deg >= 89)].sum()
        # Preserve previous V2 normal threshold for comparable results.
        legacy_horizontal += area[downward & (nz < -.999)].sum()
        if downward.any():
            i = np.argmax(np.where(downward, deg, -1))
            if deg[i] >= max_angle:
                max_angle, worst = float(deg[i]), xyz[i].tolist()
    del mesh
    return {
        'facets': count, 'bounds_xyz_minmax_mm': [lo.tolist(), hi.tolist()],
        'surface_area_mm2': float(total), 'bed_facing_base_area_mm2': float(base),
        'downward_above_base_area_mm2': float(down),
        'downward_beyond_angle_plus_0p1_area_mm2': float(beyond),
        'downward_at_least_89deg_area_mm2': float(near_horizontal),
        'downward_v2_horizontal_area_mm2': float(legacy_horizontal),
        'maximum_downward_angle_from_vertical_deg': max_angle,
        'worst_downward_triangle_xyz_mm': worst,
        'bed_plane_tolerance_mm': plane_tol,
    }


def bed_report(bounds, bed, margin, plane_tol):
    lo, hi = np.array(bounds)
    ext = hi-lo
    ext_xy_margin = ext[:2] + 2*margin
    xy_fit = bool(np.all(ext_xy_margin <= np.array(bed[:2])+plane_tol))
    z_on_bed = bool(abs(lo[2]) <= plane_tol)
    z_fit = bool(hi[2] <= bed[2]+plane_tol and lo[2] >= -plane_tol)
    return {'dimensions_mm': ext.tolist(), 'bed_xyz_mm': list(bed),
            'clearance_margin_each_side_mm': margin, 'required_xy_envelope_mm': ext_xy_margin.tolist(),
            'xy_fit_with_translation_only': xy_fit, 'zmin_on_declared_build_plane': z_on_bed,
            'z_within_nominal_bed': z_fit, 'passed': xy_fit and z_on_bed and z_fit}


def section_stream(poly, bounds, xy, layer, max_layer_cells, max_total_cells, chunk_cells):
    """V2 stencil method, but bounded XY slices/chunks, never full-volume accumulation."""
    lo, hi = np.asarray(bounds)
    # Number of midpoint samples strictly inside each axis span. Include upper
    # boundary samples only to within float epsilon, no invented material beyond.
    dims = np.maximum(1, np.floor((hi-lo)/[xy, xy, layer]+.5+EPS).astype(int))
    nx, ny, nz = map(int, dims)
    layer_cells = nx*ny
    if layer_cells > max_layer_cells or layer_cells*nz > max_total_cells:
        raise ValueError(f'bounded screening resource limit: {nx}x{ny}x{nz} samples; use explicit coarser grid or higher limits')
    chunk_depth = max(1, min(nz, chunk_cells//layer_cells))
    origin = tuple(lo+[xy/2, xy/2, layer/2])
    stencil = vtk.vtkPolyDataToImageStencil()
    stencil.SetInputData(poly)
    stencil.SetOutputOrigin(origin)
    stencil.SetOutputSpacing(xy, xy, layer)
    image = vtk.vtkImageStencilToImage()
    image.SetInputConnection(stencil.GetOutputPort())
    image.SetInsideValue(1)
    image.SetOutsideValue(0)
    image.SetOutputScalarTypeToUnsignedChar()
    grid = {'origin_xyz_mm': list(origin), 'dimensions_xyz': list(map(int, dims)),
            'total_sample_count': int(layer_cells*nz), 'max_chunk_depth': int(chunk_depth),
            'vtk_stencil_tolerance': stencil.GetTolerance()}

    def iterator():
        for z0 in range(0, nz, chunk_depth):
            z1 = min(z0+chunk_depth, nz)-1
            extent = (0,nx-1,0,ny-1,z0,z1)
            stencil.SetOutputWholeExtent(*extent)
            image.Update()
            result = image.GetOutput()
            if tuple(result.GetExtent()) != extent:
                raise ValueError(f'VTK stencil extent changed: {result.GetExtent()} != {extent}')
            values = vtk_to_numpy(result.GetPointData().GetScalars()).reshape(z1-z0+1,ny,nx)
            # Copy one slice: another VTK update may reuse the underlying buffer.
            for iz, values2d in enumerate(values, z0):
                yield iz, values2d.astype(bool)
    return grid, iterator()


def medial_core(mask, spacing, min_feature):
    # Pad to handle all-filled slices (EDT outside-array convention is otherwise biased).
    distances = distance_transform_edt(np.pad(mask, 1, constant_values=False), sampling=(spacing,spacing))[1:-1,1:-1]
    # EDT is center-to-center. Subtract half a sample from boundary distance.
    return mask & (distances - spacing/2 + EPS >= min_feature/2)


def bridge_axis(current, previous, risk, anchor_core, xy, min_anchor, max_span):
    """X-direction prior-layer anchored run screen, with optional transpose for Y."""
    candidate = np.zeros_like(risk)
    spans = np.zeros(risk.shape, dtype=np.float32)
    actual_anchor = current & previous
    gap = current & ~previous
    anchor_n = max(1, math.ceil(min_anchor/xy-EPS))
    # Opposed anchors must both have minimum contiguous length and include
    # prior-plane material wide enough for our nonstructural-marker rule.
    for row in np.flatnonzero(risk.any(axis=1)):
        changes = np.flatnonzero(np.diff(np.pad(gap[row].astype(np.int8),1)))
        for a,b in zip(changes[::2],changes[1::2]):
            # b exclusive; unsupported run cannot jump a void.
            if not risk[row,a:b].any() or a < anchor_n or b+anchor_n > current.shape[1]:
                continue
            span = (b-a)*xy
            if span > max_span + EPS:
                continue
            # A core can be one/two cells inside a support edge. Require it
            # somewhere in the minimum anchor interval, plus complete actual overlap.
            l=slice(a-anchor_n,a);r=slice(b,b+anchor_n)
            if (actual_anchor[row,l].all() and actual_anchor[row,r].all()
                    and anchor_core[row,l].any() and anchor_core[row,r].any()):
                candidate[row,a:b] = risk[row,a:b]
                spans[row,a:b] = np.where(risk[row,a:b],span,0.)
    return candidate, spans


def components_without_support(mask, previous, d, allowance, xy, origin, max_details=8):
    """4-connected sectional components without any projected previous-layer overlap."""
    if not mask.any():
        return {'count':0,'area_mm2':0.,'robust_count':0,'robust_area_mm2':0.,'details':[]}
    labs,num=label(mask)
    overlaps=np.bincount(labs[previous & mask], minlength=num+1) if previous.any() else np.zeros(num+1,dtype=int)
    counts=np.bincount(labs.ravel(),minlength=num+1)
    candidates=np.flatnonzero(overlaps[1:]==0)+1
    raw_details=[];robust_count=0;robust_area=0.
    if len(candidates):
        objects=find_objects(labs)
        for k in candidates:
            s=objects[k-1];m=(labs[s]==k);dist=d[s][m]
            min_dist=float(np.min(dist))
            robust=bool(min_dist>allowance+EPS)
            area=float(counts[k])*xy**2
            if robust:
                robust_count+=1;robust_area+=area
            raw_details.append({'area_mm2':area,'minimum_prior_distance_mm':min_dist if math.isfinite(min_dist) else None,
                 'robust_no_near_prior_support':robust,
                 'bbox_xy_mm':[origin[0]+(s[1].start-.5)*xy,origin[1]+(s[0].start-.5)*xy,
                               origin[0]+(s[1].stop-.5)*xy,origin[1]+(s[0].stop-.5)*xy]})
    return {'count':int(len(candidates)),'area_mm2':float(counts[candidates].sum())*xy**2,
            'robust_count':robust_count,'robust_area_mm2':robust_area,
            'details':sorted(raw_details,key=lambda r:r['area_mm2'],reverse=True)[:max_details]}


def risk_details(risk, robust, candidates, spans, d, xy, origin, max_details=8):
    labs,n=label(risk)
    if not n:
        return []
    counts=np.bincount(labs.ravel(),minlength=n+1)
    order=np.argsort(counts[1:])[-max_details:][::-1]+1
    objects=find_objects(labs)
    result=[]
    for k in order:
        s=objects[k-1];m=labs[s]==k;growth=float(d[s][m].max())
        area=float(counts[k])*xy**2
        result.append({'area_mm2':area,'max_growth_mm':growth if math.isfinite(growth) else None,
         'span_xy_mm':[(s[1].stop-s[1].start)*xy,(s[0].stop-s[0].start)*xy],
         'bbox_xy_mm':[origin[0]+(s[1].start-.5)*xy,origin[1]+(s[0].start-.5)*xy,
                       origin[0]+(s[1].stop-.5)*xy,origin[1]+(s[0].stop-.5)*xy],
         'robust_area_mm2':float((m&robust[s]).sum())*xy**2,
         'xy_bridge_candidate_area_mm2':float((m&candidates[s]).sum())*xy**2,
         'max_candidate_anchored_gap_span_mm':float(spans[s][m].max())})
    return result


def profile_screen(poly,bounds,xy,layer,max_overhang_deg,min_anchor,max_span,min_feature,
                   max_layer_cells,max_total_cells,chunk_cells):
    grid,sections=section_stream(poly,bounds,xy,layer,max_layer_cells,max_total_cells,chunk_cells)
    origin=grid['origin_xyz_mm'];allowed=layer*math.tan(math.radians(max_overhang_deg))
    # A one-cell diagonal grid band separates sensitivity to sampling from
    # nominal overhang growth. Both are reported; neither is a tolerance proof.
    uncertainty=math.sqrt(2)*xy
    rows=[];prev=None;prev_core=None
    first_occupied=None;last_occupied=None;occupied_layers=0;bed_samples=0
    max_finite_growth=0.;any_missing_predecessor=False
    for i,cur in sections:
        if cur.any():
            first_occupied=i if first_occupied is None else first_occupied
            last_occupied=i;occupied_layers+=1
        if i==0:
            bed_samples=int(cur.sum())
        else:
            if cur.any():
                d=distance_transform_edt(~prev,sampling=(xy,xy)) if prev.any() else np.full(cur.shape,np.inf)
                if prev.any():
                    max_finite_growth=max(max_finite_growth,float(d[cur].max()))
                else:
                    any_missing_predecessor=True
                risk=cur&(d>allowed+EPS);robust=risk&(d>allowed+uncertainty+EPS)
                core=medial_core(cur,xy,min_feature)
                # This independent eroded core check is diagnostic; do not use
                # the raw 0.05mm marker to claim an anchored feature.
                if risk.any() or not (core & prev_core).any():
                    islands=components_without_support(cur,prev,d,allowed+uncertainty,xy,origin)
                    # Use distance to previous core, not raw marker.
                    dc=distance_transform_edt(~prev_core,sampling=(xy,xy)) if prev_core.any() else np.full(cur.shape,np.inf)
                    cores=components_without_support(core,prev_core,dc,allowed+uncertainty,xy,origin)
                    if risk.any():
                        cx,sx=bridge_axis(cur,prev,risk,prev_core,xy,min_anchor,max_span)
                        cy,sy=bridge_axis(cur.T,prev.T,risk.T,prev_core.T,xy,min_anchor,max_span)
                        cy=cy.T;sy=sy.T;candidate=cx|cy
                        # Prefer the shorter feasible straight support span if both axes work.
                        span=np.where(cx&cy,np.minimum(sx,sy),np.maximum(sx,sy))
                    else:
                        candidate=np.zeros_like(cur);span=np.zeros(cur.shape,dtype=np.float32)
                    if risk.any() or islands['count'] or cores['count']:
                        maxgrowth=float(d[risk].max()) if risk.any() else 0.
                        rows.append({'layer_index':i,'z_center_mm':origin[2]+i*layer,
                         'z_top_mm':origin[2]+(i+.5)*layer,
                         'nominal_risk_area_mm2':float(risk.sum())*xy**2,
                         'robust_risk_area_mm2':float(robust.sum())*xy**2,
                         'max_growth_mm':maxgrowth if math.isfinite(maxgrowth) else None,
                         'no_previous_occupied_layer':not prev.any(),
                         'xy_bridge_candidate_area_mm2':float(candidate.sum())*xy**2,
                         'robust_unresolved_area_mm2':float((robust&~candidate).sum())*xy**2,
                         'max_candidate_anchored_gap_span_mm':float(span.max()),
                         'section_islands':islands,'thin_core_islands_diagnostic':cores,
                         'largest_risk_regions':risk_details(risk,robust,candidate,span,d,xy,origin)})
                prev_core=core
            else:
                prev_core=np.zeros_like(cur)
        if i==0:
            prev_core=medial_core(cur,xy,min_feature) if cur.any() else np.zeros_like(cur)
        prev=cur
    if first_occupied is None:
        raise ValueError('no sampled material; resolution or orientation must be reviewed')
    summary={'occupied_layers':occupied_layers,'first_occupied_layer_index':first_occupied,
      'last_occupied_layer_index':last_occupied,'first_layer_sampled_area_mm2':bed_samples*xy**2,
      'nominal_risk_layers':sum(r['nominal_risk_area_mm2']>0 for r in rows),
      'robust_risk_layers':sum(r['robust_risk_area_mm2']>0 for r in rows),
      'max_finite_previous_layer_growth_mm':max_finite_growth,
      'any_noninitial_occupied_layer_without_previous_occupied_layer':any_missing_predecessor,
      'max_nominal_risk_area_mm2':max((r['nominal_risk_area_mm2'] for r in rows),default=0.),
      'max_robust_risk_area_mm2':max((r['robust_risk_area_mm2'] for r in rows),default=0.),
      'max_robust_unresolved_area_mm2':max((r['robust_unresolved_area_mm2'] for r in rows),default=0.),
      'max_candidate_anchored_gap_span_mm':max((r['max_candidate_anchored_gap_span_mm'] for r in rows),default=0.),
      'robust_section_island_layer_count':sum(r['section_islands']['robust_count']>0 for r in rows),
      'robust_thin_core_island_layer_count_diagnostic':sum(r['thin_core_islands_diagnostic']['robust_count']>0 for r in rows)}
    return {'layer_mm':layer,'xy_sample_mm':xy,'angle_from_vertical_deg':max_overhang_deg,
            'allowed_geometric_xy_growth_mm':allowed,'sampling_uncertainty_band_mm':uncertainty,
            'minimum_xy_anchor_mm':min_anchor,'maximum_screened_xy_gap_mm':max_span,
            'thin_core_min_feature_mm':min_feature,'grid':grid,'summary':summary,'risk_layers':rows}


def investigate(path, *, validation_dir, expected_components, xy=.1, layers=(.2,),
                max_overhang_deg=45., min_anchor=.42, max_span=20., min_feature=.42,
                bed=(256.,256.,256.), bed_margin=0., plane_tol=.02, material='unspecified', nozzle=.4,
                max_layer_cells=6_000_000,max_total_cells=600_000_000,chunk_cells=8_000_000):
    raw=raw_validation(path,validation_dir,expected_components)
    raw['input']=path.name
    report={'schema':1,'input':path.name,'sha256':raw['sha256'],'bytes':path.stat().st_size,
       'orientation':'as supplied, Z-up, no transform or repair','profile_material_label':material,
       'nozzle_mm':nozzle,'raw_mesh_validation':raw,'limitations':LIMITATIONS,'profiles':[]}
    if not raw['passed']:
        report['status']='blocked_raw_mesh_validation';return report
    surface=surface_report(path,max_overhang_deg,plane_tol);report['surface']=surface
    bounds=surface['bounds_xyz_minmax_mm'];report['bed']=bed_report(bounds,bed,bed_margin,plane_tol)
    if not report['bed']['passed']:
        report['status']='blocked_declared_bed_or_orientation';return report
    reader=vtk.vtkSTLReader();reader.SetFileName(str(path));reader.Update()
    poly=reader.GetOutput()
    if poly.GetNumberOfPolys()!=surface['facets']:
        raise ValueError('VTK reader facet count differs from original raw bytes')
    v=np.asarray(poly.GetBounds()).reshape(3,2).T
    if np.max(np.abs(v-np.asarray(bounds)))>1e-5:
        raise ValueError('VTK raw bounds differ from original bytes')
    for layer in layers:
        report['profiles'].append(profile_screen(poly,bounds,xy,layer,max_overhang_deg,min_anchor,max_span,min_feature,
                                            max_layer_cells,max_total_cells,chunk_cells))
    if sha256(path)!=report['sha256']:
        raise ValueError('input changed during analysis')
    sums=[p['summary'] for p in report['profiles']]
    floating=any(s['robust_section_island_layer_count'] or s['first_occupied_layer_index']>0 for s in sums)
    # Any nominal risk remains an engineering review item even if within grid
    # sensitivity or a bounded bridge candidate; a bridge is not a slicer pass.
    review=any(s['nominal_risk_layers'] or s['robust_thin_core_island_layer_count_diagnostic'] for s in sums)
    report['status']='blocked_sampled_island' if floating else 'geometry_review_required' if review else 'screen_no_detected_risk'
    report['manufacturing_release']=False
    return report


def number(raw):
    x=float(raw)
    if not math.isfinite(x) or x<=0:raise argparse.ArgumentTypeError('positive finite value required')
    return x


def nonnegative(raw):
    x=float(raw)
    if not math.isfinite(x) or x<0:raise argparse.ArgumentTypeError('nonnegative finite value required')
    return x


def count(raw):
    x=int(raw)
    if x<=0:raise argparse.ArgumentTypeError('positive integer required')
    return x


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('stl',type=Path);p.add_argument('--output',type=Path)
    p.add_argument('--validation-dir',type=Path,default=Path(__file__).resolve().parent.parent/'swarm-validation')
    p.add_argument('--expected-components',type=count,required=True)
    p.add_argument('--orientation',required=True,choices=['z-up'],help='Explicit declaration: supplied native print-mesh has Z=0 build plane, no rotation')
    p.add_argument('--material',default='unspecified')
    p.add_argument('--nozzle',type=number,default=.4);p.add_argument('--xy',type=number,default=.1)
    p.add_argument('--layer',type=number,action='append',help='Repeat for profiles; default 0.2')
    p.add_argument('--angle',type=number,default=45.,help='overhang angle from vertical; less than 90')
    p.add_argument('--min-anchor',type=number,default=.42);p.add_argument('--max-bridge-span',type=number,default=20.)
    p.add_argument('--min-feature',type=number,default=.42)
    p.add_argument('--bed',type=number,nargs=3,default=(256.,256.,256.));p.add_argument('--bed-margin',type=nonnegative,default=0.)
    p.add_argument('--plane-tol',type=nonnegative,default=.02)
    p.add_argument('--max-layer-cells',type=count,default=6_000_000);p.add_argument('--max-total-cells',type=count,default=600_000_000)
    p.add_argument('--chunk-cells',type=count,default=8_000_000)
    p.add_argument('--fail-on-review',action='store_true',help='Exit 1 for any geometry-review status; normal screen reports candidates without approving them')
    a=p.parse_args()
    if a.angle>=90:p.error('--angle must be less than 90 deg from vertical')
    layers=a.layer or [.2]
    if len(set(layers))!=len(layers):p.error('duplicate --layer values')
    # At least 3 cells across a nominal anchor/core; finer sampling explicit.
    if a.xy>min(a.min_anchor,a.min_feature)/3 + EPS:p.error('--xy must be <= 1/3 of minimum anchor and feature widths')
    try:
        result=investigate(a.stl,validation_dir=a.validation_dir,expected_components=a.expected_components,
                 xy=a.xy,layers=layers,max_overhang_deg=a.angle,min_anchor=a.min_anchor,max_span=a.max_bridge_span,
                 min_feature=a.min_feature,bed=a.bed,bed_margin=a.bed_margin,plane_tol=a.plane_tol,
                 material=a.material,nozzle=a.nozzle,max_layer_cells=a.max_layer_cells,max_total_cells=a.max_total_cells,
                 chunk_cells=a.chunk_cells)
        status=1 if result['status'].startswith('blocked_') or (a.fail_on_review and result['status']!='screen_no_detected_risk') else 0
    except (OSError,ValueError,RuntimeError,MemoryError,ImportError) as exc:
        result={'schema':1,'status':'execution_blocked','error':str(exc) or type(exc).__name__,'manufacturing_release':False}
        status=2
    data=json.dumps(result,indent=2,allow_nan=False)+'\n'
    if a.output:
        if a.output.resolve()==a.stl.resolve():p.error('output must not overwrite the input STL')
        a.output.write_text(data)
    else:print(data,end='')
    return status


if __name__=='__main__':raise SystemExit(main())
