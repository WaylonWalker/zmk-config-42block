#!/usr/bin/env python3
"""Finer XY replay of a reported sampled section island, without clipping STL.
Uses the full raw mesh on a narrower grid with explicit safety margin. Not a
whole-model pass; crop-edge components and unresolved small details stay open.
"""
import argparse,json,math
from pathlib import Path
import numpy as np
from scipy.ndimage import distance_transform_edt
import vtk
import layer_support_qa as qa


def replay(stl,full,xy,region,top_z,layer=.2):
    evidence=json.loads(full.read_text())
    sha=qa.sha256(stl)
    if evidence.get('sha256')!=sha or not evidence.get('raw_mesh_validation',{}).get('passed'):
        raise ValueError('focus replay requires matching verified full-model raw report')
    bounds=np.asarray(evidence['surface']['bounds_xyz_minmax_mm'],dtype=float)
    x0,y0,x1,y1=region
    if not bounds[0,0]<=x0<x1<=bounds[1,0] or not bounds[0,1]<=y0<y1<=bounds[1,1] or not bounds[0,2]+layer<top_z<=bounds[1,2]:
        raise ValueError('focus region and top-Z must be inside source bounds')
    reader=vtk.vtkSTLReader();reader.SetFileName(str(stl));reader.Update();poly=reader.GetOutput()
    if poly.GetNumberOfPolys()!=evidence['surface']['facets']:
        raise ValueError('focus reader facets differ from full raw report')
    local=[[x0,y0,bounds[0,2]],[x1,y1,top_z]]
    grid,sections=qa.section_stream(poly,local,xy,layer,6_000_000,40_000_000,4_000_000)
    origin=grid['origin_xyz_mm'];prev=None;rows=[];allowance=layer+math.sqrt(2)*xy
    for i,cur in sections:
        if prev is not None and cur.any():
            d=distance_transform_edt(~prev,sampling=(xy,xy)) if prev.any() else np.full(cur.shape,np.inf)
            q=qa.components_without_support(cur,prev,d,allowance,xy,origin,max_details=100)
            if q['count']>len(q['details']):
                raise ValueError('too many focused islands; narrow or inspect region')
            kept=[]
            for item in q['details']:
                l,b,r,t=item['bbox_xy_mm']
                margin=min(l-x0,b-y0,x1-r,y1-t)
                dp=item['minimum_prior_distance_mm']
                kept.append(item|{'minimum_focus_margin_mm':float(margin),
                      'interior_bounded_prior_distance':bool(dp is not None and margin>dp+math.sqrt(2)*xy)})
            if kept:
                rows.append({'z_center_mm':origin[2]+i*layer,'section_islands':kept})
        prev=cur
    if qa.sha256(stl)!=sha:raise ValueError('source STL changed during replay')
    return {'schema':1,'input':stl.name,'input_sha256':sha,'full_report_sha256':qa.sha256(full),
            'roi_xy_mm':region,'top_z_mm':top_z,'xy_sample_mm':xy,'layer_mm':layer,'grid':grid,
            'rows':rows,'manufacturing_release':False,
            'limitations':'Full mesh unchanged; only occupancy grid is cropped. Ignore edge-touching / unbounded-distance components. This is focused section evidence, not slicer or full-body qualification.'}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('stl',type=Path);p.add_argument('--full-report',required=True,type=Path)
    p.add_argument('--roi',nargs=4,type=float,required=True);p.add_argument('--top-z',type=qa.number,required=True)
    p.add_argument('--xy',type=qa.number,default=.05);p.add_argument('--layer',type=qa.number,default=.2);p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    if a.output.resolve() in (a.stl.resolve(),a.full_report.resolve()):p.error('output must not overwrite supplied input')
    result=replay(a.stl,a.full_report,a.xy,a.roi,a.top_z,a.layer)
    a.output.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
