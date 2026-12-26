from bridge_seam import *
import vtk, numpy as np
from vtk.util.numpy_support import vtk_to_numpy
from pathlib import Path

def valid(shape,name):
    assert shape.isValid() and len(shape.Solids())==1,(name,shape.isValid(),len(shape.Solids()))
def mesh(file,s,enforce_support=True):
    cq.exporters.export(s,str(file),tolerance=.012,angularTolerance=.07)
    dt=np.dtype([('norm','<f4',3),('tri','<f4',(3,3)),('attr','<u2')])
    raw=np.fromfile(file,dt,offset=84)['tri'].astype(float)
    n=np.cross(raw[:,1]-raw[:,0],raw[:,2]-raw[:,0]);length=np.linalg.norm(n,axis=1)
    assert (length<1e-12).sum()==0,('raw degenerate',int((length<1e-12).sum()),str(file))
    n=n/length[:,None]
    floor=raw[:,:,2].max(1)<1e-6
    down=(n[:,2]<-1e-7)&~floor
    angle=np.degrees(np.arcsin((-n[:,2]).clip(-1,1)))
    flat_tips=down&(angle>80)
    tip_spans=[]
    for tri in raw[flat_tips]:
        span=float(tri[:,1].max()-tri[:,1].min())  # all strips longitudinal X; circular tip also bounded in Y
        tip_spans.append(span)
    sloped=down&~flat_tips
    r=vtk.vtkSTLReader();r.SetFileName(str(file));r.Update();m=r.GetOutput()
    fe=vtk.vtkFeatureEdges();fe.SetInputData(m);fe.BoundaryEdgesOn();fe.NonManifoldEdgesOn();fe.FeatureEdgesOff();fe.ManifoldEdgesOff();fe.Update()
    conn=vtk.vtkPolyDataConnectivityFilter();conn.SetInputData(m);conn.SetExtractionModeToAllRegions();conn.Update()
    xyz=vtk_to_numpy(m.GetPoints().GetData());idx=vtk_to_numpy(m.GetPolys().GetConnectivityArray()).reshape(-1,3);tri=xyz[idx]
    cross=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);signed=float(np.sum(tri[:,0]*np.cross(tri[:,1],tri[:,2]))/6)
    row=dict(triangles=len(idx),boundary_or_nonmanifold_edges=fe.GetOutput().GetNumberOfCells(),components=conn.GetNumberOfExtractedRegions(),degenerate_triangles=int((np.linalg.norm(cross,axis=1)<1e-12).sum()),signed_volume_mm3=signed)
    row['raw_degenerate_triangles']=int((length<1e-12).sum())
    row['max_nonflat_downward_mesh_angle_deg']=float(angle[sloped].max()) if sloped.any() else 0
    row['flat_tip_triangle_count']=int(flat_tips.sum())
    row['max_flat_roof_y_span_mm']=max(tip_spans,default=0)
    if enforce_support:
        assert row['max_flat_roof_y_span_mm']<=.12,(file,row)
        assert row['max_nonflat_downward_mesh_angle_deg']<=47,(file,row)
    assert row['boundary_or_nonmanifold_edges']==0 and row['components']==1 and row['degenerate_triangles']==0 and signed>0,row
    return row
def bdryguard0(cx,cy,p):
    # Radius guard around actual insert location, excluding intentionally cut bore.
    return [cyl(cx+dx,cy,p.insert_start,p.insert_od/2+p.guard,p.insert_len) for dx in (-p.half_spacing,p.half_spacing)]
def make_body(stock,cx,cy,p,wire=False,wire_y=-28,pair=None):
    t,wells=cut_tools(cx,cy,p)
    a=stock.intersect(box(cx-50,cx-p.seam_gap/2,cy-50,cy+50,-.1,30)).clean()
    b=stock.intersect(box(cx+p.seam_gap/2,cx+50,cy-50,cy+50,-.1,30)).clean()
    if pair is not None:a,b=pair
    valid(a,'center pre-hole');valid(b,'side pre-hole')
    # native 45deg groove runs parallel to X along full proof crop.
    wtool=link(cx,wire_y,-51,51,p.wire_halfwidth,(p.wire_halfwidth-p.tip_r)/p.slope,-.1,p.slope) if wire else None
    guards=bdryguard0(cx,cy,p)
    guard_results=[]
    for g,h in zip(guards,(a,b)):
        outside=g.cut(h).Volume()
        guard_results.append({'outside_before_hole':outside,'wire_gap_overlap':g.intersect(wtool).Volume() if wtool else 0})
    a=a.cut(t).clean();b=b.cut(t).clean()
    if wtool:
        a=a.cut(wtool).clean();b=b.cut(wtool).clean()
    valid(a,'center');valid(b,'side')
    k=key(cx,cy,p);valid(k,'key')
    ki=k.translate((0,0,p.installed_shift))
    step_checks=[]
    # Key inserts from bottom, vertically; sweep sampled along Z from totally below.
    for z in [-10,-3,-1,0,2,p.access_z,p.installed_shift]:
        kk=k.translate((0,0,z))
        ov=max(kk.intersect(a).Volume(),kk.intersect(b).Volume())
        step_checks.append({'key_z':z,'overlap_mm3':ov})
        assert ov<1e-5,(z,ov)
    metal=[];access=[]
    for dx in (-p.half_spacing,p.half_spacing):
        c=cx+dx
        screw_s=screw(c,cy,p)
        vals=[screw_s.intersect(h).Volume() for h in (a,b,ki)]
        assert max(vals)<1e-5,(dx,vals)
        # Driver envelope Ø3.0 from bottom to countersunk screw drive face.
        drv=cyl(c,cy,-15,1.5,15+p.installed_shift-p.screw_head_h)
        vals2=[drv.intersect(h).Volume() for h in (a,b,ki)]
        assert max(vals2)<1e-5,(dx,vals2)
        metal.append(vals);access.append(vals2)
    assert a.intersect(b).Volume()<1e-5
    wire_clear=0 if wtool is None else ki.intersect(wtool).Volume()
    if wtool:assert wire_clear<1e-5
    return a,b,k,dict(parameter=asdict(p),derived=dict(pocket_radius=p.pocket_radius,insert_start=p.insert_start,blind_top=p.blind_top,tip_z=p.tip,key_rise=p.rise,socket_head_nominal_engagement=min(p.insert_len,p.screw_len+p.installed_shift-p.insert_start),min_screw_head_ligament=p.key_radius-p.screw_head_r,key_top_hole_ligament=p.key_radius-p.rise*p.slope-p.screw_pass_r,socket_head_bottom_clearance=p.installed_shift-p.screw_head_h),guards=guard_results,key_assembly_checks=step_checks,screw_overlap_mm3=metal,driver_access_mm3=access,wire_key_overlap_mm3=wire_clear,volume_mm3=[a.Volume(),b.Volume(),k.Volume()])
def write_case(name,stock,cx,cy,p,wire=False,wire_y=-28):
    a,b,k,rep=make_body(stock,cx,cy,p,wire,wire_y)
    out=Path('proof-output')/name;out.mkdir(parents=True,exist_ok=True)
    for n,s in [('center',a),('side',b),('splice-key',k)]:
        cq.exporters.export(s,str(out/(n+'.step')))
        q=cq.importers.importStep(str(out/(n+'.step'))).val();valid(q,'roundtrip '+n)
        assert abs(q.Volume()-s.Volume())<1e-5
        # Original bottom-up orientation, no rotation.
        rep[n+'_mesh']=mesh(out/(n+'-flat-print.stl'),s)
    (out/'proof.json').write_text(json.dumps(rep,indent=2));print(name,json.dumps(rep),flush=True)
    return rep
if __name__=='__main__':
    # First generate standalone surrogate, not an integration proof.
    p=Bridge();stock=box(-17,17,-13,13,0,17)
    r=write_case('front-test-coupon',stock,0,0,p,True,9)
    # one parameter-only modification uses same generators and actual BReps
    vr=write_case('front-loose-coupon',stock,0,0,replace(p,clearance=.35),True,9)
    assert abs(r['volume_mm3'][0]-vr['volume_mm3'][0])>1
    p=Bridge()
    write_case('rear-test-coupon',box(-17,17,-13,13,0,21),0,0,p)
