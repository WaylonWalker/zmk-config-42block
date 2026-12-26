#!/usr/bin/env python3
"""Macro15 V3 exact native accessory replay against a chosen verified cold body.
Retains original case/support raw triangles. A separate projected-gap layer
screen considers intended support tops; it is NOT a previous-layer bond or
slicer/physical proof. No geometry is modified.
"""
import argparse,hashlib,json,math,struct
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import cadquery as cq
import numpy as np
from scipy.ndimage import distance_transform_edt
import vtk
from vtk.util.numpy_support import vtk_to_numpy
import layer_support_qa as qa

V=cq.Vector
PREFIX='narrow-merged/sacrificial-supports-v3/'
PARTS={
 'battery':('support-battery','ca3f9d761de1925c85125e8037583b6f5155b56049a075d1b2b6da32296afa1d','9ec1a80a782e3ef84cc4efc146742e5d42a6d2ec6117b227671e5d631ef03a2b'),
 'nrf':('support-nrf-v3','bdfd2421655cab25a53de3a7492190e8a4c5aa11fa6b07bea5d27a2e65d708c7','dcb1bdca293bd86fb0fa23bdc341947bf0f5967712d16c5f3d13bc51a51e223d'),
}
# Actual authored V3 roof planes and ROI coordinates, from archived support
# fit/bridge audits. They are not inferred from the case STL.
ROOFS=[('battery','battery',10.,(-14,38,-70,-37)),
       ('nrf-main','nrf',14.,(-51,-21,-89,-53)),
       ('nrf-lower-wings','nrf',8.,(-54.2,-23.8,-54.2,-26.5))]


def load_step(path):
    s=cq.importers.importStep(str(path)).val()
    if not s.isValid() or len(s.Solids())!=1:raise ValueError(f'invalid expected one-solid STEP: {path.name}')
    return s

def bounds(s):
    b=s.BoundingBox();return [b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax]

def common(a,b):return sum(x.Volume() for x in a.intersect(b).Solids())


def load_mesh(path):
    r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update();return r.GetOutput()


def sample(poly,z,x0,y0,nx,ny,xy):
    st=vtk.vtkPolyDataToImageStencil();st.SetInputData(poly);st.SetOutputOrigin(x0+xy/2,y0+xy/2,z)
    st.SetOutputSpacing(xy,xy,1.);st.SetOutputWholeExtent(0,nx-1,0,ny-1,0,0)
    im=vtk.vtkImageStencilToImage();im.SetInputConnection(st.GetOutputPort());im.SetInsideValue(1);im.SetOutsideValue(0);im.SetOutputScalarTypeToUnsignedChar();im.Update()
    return vtk_to_numpy(im.GetOutput().GetPointData().GetScalars()).reshape(ny,nx).astype(bool)


def projected_screen(body,support,z,roi,xy=.14,layer=.2,gap=.2,margin=3.,min_anchor=.42,max_span=20.):
    x0,x1,y0,y1=roi;X=x0-margin;Y=y0-margin
    nx=math.ceil((x1-x0+2*margin)/xy);ny=math.ceil((y1-y0+2*margin)/xy)
    xs=X+xy/2+np.arange(nx)*xy;ys=Y+xy/2+np.arange(ny)*xy
    # risk target layer and actual body predecessor; the support plane is
    # deliberately one additional 0.2mm lower to account for the design gap.
    target_z=z+layer/2;prior_z=target_z-layer;support_sample_z=prior_z-gap
    cur=sample(body,target_z,X,Y,nx,ny,xy);prev=sample(body,prior_z,X,Y,nx,ny,xy)
    sup=sample(support,support_sample_z,X,Y,nx,ny,xy)
    region=(xs[None,:]>=x0)&(xs[None,:]<=x1)&(ys[:,None]>=y0)&(ys[:,None]<=y1)
    allowed=layer+math.sqrt(2)*xy;d=distance_transform_edt(~prev,sampling=(xy,xy))
    risk=cur&(d>allowed)&region
    if not risk.any():raise ValueError('no actual robust roof risk in declared roi')
    projected=prev|sup;dc=distance_transform_edt(~projected,sampling=(xy,xy))
    remaining=risk&(dc>allowed);core=qa.medial_core(projected,xy,min_anchor)
    cx,sx=qa.bridge_axis(cur,projected,remaining,core,xy,min_anchor,max_span)
    cy,sy=qa.bridge_axis(cur.T,projected.T,remaining.T,core.T,xy,min_anchor,max_span)
    cy=cy.T;sy=sy.T;candidate=cx|cy;span=np.where(cx&cy,np.minimum(sx,sy),np.maximum(sx,sy))
    area=lambda a:float(a.sum())*xy**2
    return {'roof_z_mm':z,'roi_xy_mm':list(roi),'grid_xy_mm':xy,'body_midlayer_z_mm':target_z,
      'body_previous_midlayer_z_mm':prior_z,'support_sample_z_mm':support_sample_z,'intended_gap_mm':gap,
      'assumed_support_top_projected_across_positive_gap':True,'body_robust_risk_area_mm2':area(risk),
      'body_max_prior_growth_mm':float(d[risk].max()),'support_direct_projection_on_risk_area_mm2':area(risk&sup),
      'risk_within_angle_band_after_projection_area_mm2':area(risk&~remaining),
      'remaining_robust_risk_area_mm2':area(remaining),'max_prior_or_projected_support_distance_mm':float(dc[risk].max()),
      'remaining_xy_bridge_candidate_area_mm2':area(candidate),'remaining_xy_candidate_max_gap_mm':float(span.max()),
      'remaining_unresolved_area_mm2':area(remaining&~candidate),
      'limitation':'Projection across intentionally positive air gap assumes extrudate spans/contact; XY-only bridge search is conservative and not the same as the existing 16-direction projected span audit.'}


def combine_raw(out,paths):
    # Original raw triangle bytes unchanged; new container header and face count only.
    count=0
    with out.open('wb') as dest:
        dest.write(b'Macro15 actual source case and two separate V3 supports; QA ONLY'.ljust(80,b' '));dest.write(struct.pack('<I',0))
        for p in paths:
            with p.open('rb') as src:
                n,=struct.unpack_from('<I',src.read(84),80)
                if p.stat().st_size!=84+n*50:raise ValueError('invalid raw member')
                count+=n
                while data:=src.read(1024*1024):dest.write(data)
        dest.seek(80);dest.write(struct.pack('<I',count))


def inspect(case_step,case_stl,case_proof,full_report,archive,validation_dir):
    proof=json.loads(case_proof.read_text()); c=proof['raw']['case'];f=json.loads(full_report.read_text())
    stl_sha=qa.sha256(case_stl);step_sha=qa.sha256(case_step)
    if stl_sha!=c['print_mesh_sha256'] or step_sha!=c['step_sha256'] or stl_sha!=f['sha256'] or not f['raw_mesh_validation']['passed']:
        raise ValueError('case STEP/raw print STL must match actual producer proof and independent case screen')
    if abs(f['surface']['bounds_xyz_minmax_mm'][0][2])>1e-4:raise ValueError('case not in declared near-Z0 build pose')
    body=load_step(case_step);b=bounds(body)
    if abs(b[2])>1e-4:raise ValueError('case STEP world and print Z datums differ')
    report={'schema':1,'scope':'Actual retained V3 separate native supports, rechecked against exact cold direct-board Macro15 STEP in original world/print pose; no geometry modification.',
      'source_commit':proof['source_commit'],'case_step_sha256':step_sha,'case_print_stl_sha256':stl_sha,
      'full_report_sha256':qa.sha256(full_report),'support_archive_sha256':qa.sha256(archive),'supports':{},
      'projection':[],'manufacturing_release':False}
    with TemporaryDirectory(prefix='coprint-native-audit-') as tmp:
        tmp=Path(tmp);support_steps={};meshes={};parts=[]
        with ZipFile(archive) as z:
            # Actual files from user's native support checkpoint, pinned to previously published raw audit.
            for name,(stem,hstl,hstep) in PARTS.items():
                paths=[]
                for ext,digest in (('.step',hstep),('.stl',hstl)):
                    data=z.read(PREFIX+stem+ext)
                    if hashlib.sha256(data).hexdigest()!=digest:raise ValueError(f'archive {stem+ext} hash mismatch')
                    p=tmp/(stem+ext);p.write_bytes(data);paths.append(p)
                support_steps[name]=load_step(paths[0]);meshes[name]=load_mesh(paths[1]);parts.append(paths[1])
                s=support_steps[name];bb=s.BoundingBox();g=3.
                if abs(bb.zmin)>1e-6:raise ValueError(f'{name} support is not original print pose')
                clip=cq.Solid.makeBox(bb.xlen+2*g,bb.ylen+2*g,b[5]-b[2]+2,V(bb.xmin-g,bb.ymin-g,b[2]-1))
                crop=body.intersect(clip);assert crop.isValid() and crop.Solids()
                base=[face for face in s.Faces() if abs(face.BoundingBox().zmin)<1e-6 and abs(face.BoundingBox().zmax)<1e-6]
                assert base
                # Actual native support generator uses only vertical columns from z0
                # (H rails, lower wing pads, low ties), so base footprint includes
                # XY silhouette. Sweep footprint downward plus original support.
                spin=[cq.Solid.extrudeLinear(face.outerWire(),[w for w in face.Wires() if not w.isSame(face.outerWire())],V(0,0,-bb.zmax-2)) for face in base]
                overlap=common(crop,s);gap=s.distance(crop);swept=overlap+sum(common(crop,q) for q in spin)
                contact=common(crop,s.translate((0,0,.3)))
                report['supports'][name]={'step_sha256':hstep,'raw_stl_sha256':hstl,'bounds_mm':bounds(s),
                   'native_static_overlap_mm3':overlap,'exact_native_minimum_gap_mm':gap,
                   'continuous_downward_extraction_overlap_mm3':swept,'contact_plus_0p3mm_overlap_mm3':contact,
                   'crop_xy_margin_mm':g,'fit_gate_pass':overlap<1e-6 and gap>=.1999 and swept<1e-6 and contact>0}
                print(name,report['supports'][name],flush=True)
        both=common(support_steps['battery'],support_steps['nrf']);report['between_supports_overlap_mm3']=both
        if both>=1e-6 or not all(x['fit_gate_pass'] for x in report['supports'].values()):
            report['status']='blocked_actual_native_coprint_fit';return report
        combined=tmp/'macro15-cold-plus-actual-V3-supports.stl';combine_raw(combined,[case_stl,*parts]);raw=qa.raw_validation(combined,validation_dir,3)
        raw['input']=combined.name;report['combined_raw_three_component_audit']=raw
        if not raw['passed']:
            report['status']='blocked_combined_raw';return report
        body_mesh=load_mesh(case_stl)
        for roof,name,z,roi in ROOFS:
            row=projected_screen(body_mesh,meshes[name],z,roi)
            report['projection'].append({'roof':roof,'support':name,**row});print(roof,row,flush=True)
        report['status']='native_coprint_fit_pass_projection_review_required'
        report['explicit_limits']='Supports remain separate solids and positive gap. Projected roof screen does not demonstrate actual extrusion support. Early raceway-strip island is outside both supports, still open. No physical or slicer approval.'
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('case-step','case-stl','case-proof','full-report','support-zip','validation-dir','output'):
        p.add_argument('--'+key,required=True,type=Path)
    a=p.parse_args()
    inputs=(a.case_step,a.case_stl,a.case_proof,a.full_report,a.support_zip)
    if a.output.resolve() in {value.resolve() for value in inputs}:p.error('output must not overwrite supplied input')
    report=inspect(a.case_step,a.case_stl,a.case_proof,a.full_report,a.support_zip,a.validation_dir)
    a.output.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    raise SystemExit(1 if report['status'].startswith('blocked') else 0)
