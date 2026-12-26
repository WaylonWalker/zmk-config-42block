"""Three real Porta right keys and original underside trace dimensions.

Native geometry only. The row trace is derived from original FS Sketch43
pitch/stagger and 2mm trace_diameter, original analytic cylindrical axes
z=.9, local y=key y+14, transition x=shoulder_gap/2+pitch+8.2.
Local branch axes x=key x+6.9, z=.8 from original cylindrical faces.
Exact original arc/end chronology was not recovered: bend radius and
connector end lengths are a NEW illustrative reconstruction, not a replica.
All term roles/net identity provisional; no actual firmware generated.
"""
from dataclasses import dataclass,asdict
from pathlib import Path
import cadquery as cq, math,json,numpy as np
from layout_exact import Layout,build as keys,rotate
from assemble_negative_v6 import build as negative
from serial_ops import cut,intersect,fuse
V=cq.Vector
@dataclass(frozen=True)
class Trace:
    diameter:float=2.
    trunk_z:float=.9
    branch_z:float=.8
    behind_key:float=14.
    branch_x:float=6.9
    branch_start_y:float=6.
    branch_end_overlap:float=.6
    transition_from_col1:float=8.2
    bend_radius:float=2.5 # new radiused bend, not original exact
    guard_wall:float=.4
    preferred_wall:float=.8
    assumed_wire_diameter:float=1.
    crop_left:float=57.
    crop_right:float=121.
    crop_front:float=25.
    crop_back:float=66.
    host_height:float=23.

def path(points,r):
    a=np.array(points,float); e=[]; start=a[0]; V3=lambda p:V(*map(float,p))
    for i in range(1,len(a)-1):
        u=a[i]-a[i-1];w=a[i+1]-a[i];lu=np.linalg.norm(u);lw=np.linalg.norm(w);u/=lu;w/=lw
        theta=math.acos(np.clip(u@w,-1,1));t=r*math.tan(theta/2)
        assert t<min(lu,lw)*.76
        x=a[i]-u*t;y=a[i]+w*t;c=x+r*(w-u*(u@w))/np.linalg.norm(w-u*(u@w));mid=c+r*((x-c)+(y-c))/np.linalg.norm((x-c)+(y-c))
        e.append(cq.Edge.makeLine(V3(start),V3(x)));e.append(cq.Edge.makeThreePointArc(V3(x),V3(mid),V3(y)));start=y
    e.append(cq.Edge.makeLine(V3(start),V3(a[-1])))
    return cq.Wire.assembleEdges(e)
def sweep(points,r,fillet=2.5):
    w=path(points,fillet) if len(points)>2 else cq.Wire.assembleEdges([cq.Edge.makeLine(V(*points[0]),V(*points[1]))])
    u=np.asarray(points[1])-points[0];u=u/np.linalg.norm(u)
    s=cq.Solid.sweep(cq.Wire.makeCircle(r,V(*points[0]),V(*u)),[],w,makeSolid=True,isFrenet=False)
    assert s.isValid() and len(s.Solids())==1
    return s,w.Length()
def valid(s,n):
    assert s.isValid() and len(s.Solids())==1,(n,s.isValid(),len(s.Solids()))
    return s
def build(p=Trace(),lay=Layout()):
    # Three top physical-row keys: right layout's columns 0,1,2 (IDs 4,3,1).
    ks=keys(lay); ids=[3,2,0];selected=[ks[i] for i in ids]
    local=[rotate(k['x'],k['y'],-lay.cluster_yaw) for k in selected]
    blank=cq.Solid.makeBox(p.crop_right-p.crop_left,p.crop_back-p.crop_front,p.host_height,V(p.crop_left,p.crop_front,0))
    cutter=negative(marker_diameter=.05)
    tools=[cutter.translate((x,y,0)) for x,y in local]
    # Work in true cluster local orientation then rotate assembly globally.
    # All selected keys have the same cluster yaw by source.
    body=blank;stages=[]
    for i,t in zip(ids,tools):
        before=body.Volume();body=valid(cut(body,t),f'key {i+1}')
        stages.append(dict(key=i+1,removed_mm3=before-body.Volume(),remaining_mm3=body.Volume()))
        print('key cut',stages[-1],flush=True)
    x0,y0=local[0];x1,y1=local[1];x2,y2=local[2]
    xt=x1+p.transition_from_col1
    trunk_points=[(p.crop_left-.5,y0+p.behind_key,p.trunk_z),(xt,y1+p.behind_key,p.trunk_z),(xt,y2+p.behind_key,p.trunk_z),(p.crop_right+.5,y2+p.behind_key,p.trunk_z)]
    trunk,l=sweep(trunk_points,p.diameter/2,p.bend_radius)
    branches=[];branch_points=[]
    for x,y in local:
        pts=[(x+p.branch_x,y+p.branch_start_y,p.branch_z),(x+p.branch_x,y+p.behind_key+p.branch_end_overlap,p.branch_z)]
        b,L=sweep(pts,p.diameter/2)
        branches.append(b);branch_points.append(pts)
    # Each branch intentionally communicates with its own socket and same
    # row trunk; intersection into any OTHER switch cut is a defect.
    relations=[]
    for i,b in enumerate(branches):
        target=intersect(b,tools[i]).Volume()
        others=[intersect(b,t).Volume() for j,t in enumerate(tools) if i!=j]
        trunk_overlap=intersect(b,trunk).Volume()
        distances=[b.distance(t) for j,t in enumerate(tools) if i!=j]
        relations.append(dict(key=ids[i]+1,expected_socket_overlap_mm3=target,trunk_overlap_mm3=trunk_overlap,foreign_socket_overlap_mm3=others,foreign_socket_min_distance_mm=min(distances)))
    # Guard only within host (underside-open route and both coupon cut ends
    # are intentionally exempt); check against actual pre-route material.
    clip=cq.Solid.makeBox(p.crop_right-p.crop_left-4,p.crop_back-p.crop_front,p.host_height,V(p.crop_left+2,p.crop_front,0))
    guards=[]
    for wall in [p.guard_wall,p.preferred_wall]:
        g,_=sweep(trunk_points,p.diameter/2+wall,p.bend_radius)
        gc=intersect(g,clip)
        guards.append(dict(wall_mm=wall,guard_host_volume_mm3=gc.Volume(),guard_outside_pre_route_material_mm3=cut(gc,body).Volume(),trunk_distance_to_each_socket_mm=[trunk.distance(t) for t in tools],guard_overlap_each_socket_mm3=[intersect(gc,t).Volume() for t in tools]))
    print('relations',relations,'guards',guards,flush=True)
    before=body.Volume()
    body=valid(cut(body,trunk),'trunk')
    for i,b in enumerate(branches):body=valid(cut(body,b),f'branch {i}')
    # Actual terminals, known native relief centers. Electrical role not
    # known and not asserted from mere geometry.
    terminals=[]
    for i,k,(x,y) in zip(ids,selected,local):
        pts=[]
        for role,dx,dy in [('A',-3.81,2.54),('B',2.54,5.08)]:
            X,Y=rotate(x+dx,y+dy,lay.cluster_yaw)
            pts.append(dict(id=role,center_mm=[X,Y,2.95],diameter_mm=3.,z=[2.55,3.35],electrical_role=None))
        terminals.append(dict(key=i+1,pose=k,terminals=pts))
    out=body.rotate((0,0,0),(0,0,1),lay.cluster_yaw)
    # Exact mouth widths for circular underside channel at z=.9 or .8.
    open_trunk=2*math.sqrt((p.diameter/2)**2-p.trunk_z**2)
    open_branch=2*math.sqrt((p.diameter/2)**2-p.branch_z**2)
    report=dict(status='EXPERIMENTAL THREE-KEY TRACE PROOF, NOT ELECTRICAL ROUTING OR EXACT SOURCE REPLICA',source={'trace_diameter':'FeatureScript trace_diameter=2mm and Sketch43/44 Sweep16 source','path':'FS original pitch/stagger constraints + audited original cylinder axes z=.9 row, z=.8 branch; exact end and bend details new trial geometry','geometry':'V6 exact .05 marker is intentionally nonprinting management connection'},params=asdict(p),layout=asdict(lay),keys=terminals,stages=stages,trunk_points_local_mm=trunk_points,branch_points_local_mm=branch_points,trunk_length_mm=l,relations=relations,guards=guards,trunk_open_mouth_mm=open_trunk,branch_open_mouth_mm=open_branch,assumed_wire_diameter_mm=p.assumed_wire_diameter,route_removed_mm3=before-body.Volume(),volume_mm3=out.Volume(),valid=out.isValid(),solids=len(out.Solids()),logical_roles='Provisional only; original whole keyboard 42 keys, 84 contact reliefs, 4 rows and 12 columns; not verified all paths.')
    return out,report
if __name__=='__main__':
    out=Path('out');out.mkdir(exist_ok=True)
    s,r=build();(out/'routing-proof.json').write_text(json.dumps(r,indent=2))
    cq.exporters.export(s,str(out/'three-key-trace.step'))
    cq.exporters.export(s,str(out/'three-key-trace.stl'),tolerance=.025,angularTolerance=.1)
    print('done',r['valid'],r['solids'],r['volume_mm3'],flush=True)
