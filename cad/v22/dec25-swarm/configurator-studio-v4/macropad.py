"""Native parametric hand-wired MX 2x3 test macropad. No imported geometry."""
import argparse,json,math
from dataclasses import dataclass,asdict,replace
from pathlib import Path
from collections import Counter
import cadquery as cq
from seat_upper import Seat,build as build_seat
V=cq.Vector
@dataclass(frozen=True)
class Pad:
    columns:int=3
    rows:int=2
    pitch:float=19.05
    margin:float=5.0
    wall:float=2.8
    corner:float=4.0
    cavity_depth:float=15.35
    cover_thickness:float=3.0
    boss_radius:float=4.5
    boss_inset:float=4.6
    insert_diameter:float=5.6
    insert_depth:float=7.5
    m4_clearance:float=4.5
    cable_width:float=12.0
    cable_height:float=6.0
    seat_allowance:float=0.0
def rounded(w,d,r,z,h):
    wire=cq.Sketch().rect(w,d).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((0,0,z))
    return cq.Solid.extrudeLinear(wire,[],V(0,0,h))
def cyl(r,h,x,y,z):
    return cq.Solid.makeCylinder(r,h,V(x,y,z))
def valid(s,name):
    assert s.isValid() and len(s.Solids())==1 and s.Volume()>0,name
    return s
def generate(p):
    assert p.rows>=2 and p.columns>=2 and p.margin>=5
    assert p.wall>0 and p.boss_radius>p.insert_diameter/2+1
    assert p.cavity_depth>p.insert_depth and p.cover_thickness>2
    assert p.cable_height<p.cavity_depth and p.boss_inset>=p.boss_radius
    s=Seat()
    assert -.25<=p.seat_allowance<=.6, 'seat allowance is limited to the fit-study range'
    # Total opening-width allowance; maintain tangent centers by changing radii by half.
    s=replace(s,switch_width=s.switch_width+p.seat_allowance,clip_width=s.clip_width+p.seat_allowance,
              housing_width=s.housing_width+p.seat_allowance,
              switch_radius=s.switch_radius+p.seat_allowance/2,clip_radius=s.clip_radius+p.seat_allowance/2,
              housing_radius=s.housing_radius+p.seat_allowance/2)
    width=p.columns*p.pitch+2*p.margin
    depth=p.rows*p.pitch+2*p.margin
    bot=s.switch_bottom-p.cavity_depth
    top=s.housing_bottom
    outer=rounded(width,depth,p.corner,bot,top-bot)
    inner=rounded(width-2*p.wall,depth-2*p.wall,max(.5,p.corner-p.wall),bot-.1,p.cavity_depth+.1)
    case=valid(outer.cut(inner).clean(),'case shell')
    positions=[(i*p.pitch-(p.columns-1)*p.pitch/2,j*p.pitch-(p.rows-1)*p.pitch/2) for j in range(p.rows) for i in range(p.columns)]
    mounts=[(sgx*(width/2-p.boss_inset),sgy*(depth/2-p.boss_inset)) for sgx in [-1,1] for sgy in [-1,1]]
    for x,y in mounts:
        case=valid(case.fuse(cyl(p.boss_radius,p.cavity_depth+.1,x,y,bot)).clean(),'fused boss')
    uncut=case.Volume()
    cutter=build_seat(s)
    removals=[]
    for x,y in positions:
        start=case.Volume()
        case=valid(case.cut(cutter.translate((x,y,0))).clean(),'switch seat')
        removals.append(start-case.Volume())
    assert min(removals)>900 and max(removals)-min(removals)<.001,removals
    for x,y in mounts:
        case=valid(case.cut(cyl(p.insert_diameter/2,p.insert_depth+.01,x,y,bot-.01)).clean(),'insert pilot')
    # Rear open-edge rectangular notch; wires may be grommeted. Does not require a bridging ceiling in plate-down print.
    notch=cq.Solid.makeBox(p.cable_width,p.wall+.4,p.cable_height+.1,V(-p.cable_width/2,depth/2-p.wall-.2,bot-.1))
    case=valid(case.cut(notch).clean(),'cable notch')
    cover=rounded(width,depth,p.corner,bot-p.cover_thickness,p.cover_thickness)
    for x,y in mounts:
        cover=valid(cover.cut(cyl(p.m4_clearance/2,p.cover_thickness+.2,x,y,bot-p.cover_thickness-.1)).clean(),'cover hole')
    # No snap or connector retention claim; cover is flat with four screw clearances.
    assert abs(case.intersect(cover).Volume())<.0001,'case and cover material overlap'
    return case,cover,dict(params=asdict(p),seat=asdict(s),dimensions_mm={'width':width,'depth':depth,'assembly_height':top-bot+p.cover_thickness,'plate_thickness':top-s.switch_bottom,'cavity_depth':p.cavity_depth,'usable_width_excluding_walls':width-2*p.wall,'usable_depth_excluding_walls':depth-2*p.wall,'min_boss_radial_wall':p.boss_radius-p.insert_diameter/2},switch_positions_mm=positions,m4_mount_positions_mm=mounts,seat_removal_mm3=removals,pre_seat_case_volume=uncut,case_cover_intersection_mm3=case.intersect(cover).Volume())
def inspect_mesh(shape,tol=.03):
    verts,tris=shape.tessellate(tol,.1)
    # Tessellator emits distinct indices on adjacent BREP faces; weld by round-to-1e-5 mm.
    keys=[tuple(round(v,5) for v in v.toTuple()) for v in verts]
    counter=Counter(); degenerate=0; volume=0.; direction=Counter()
    for t in tris:
        a,b,c=[keys[i] for i in t]
        if len({a,b,c})<3:
            degenerate+=1;continue
        va,vb,vc=V(*a),V(*b),V(*c)
        cross=(vb-va).cross(vc-va)
        if cross.Length<1e-10:
            degenerate+=1;continue
        volume+=va.dot(vb.cross(vc))/6
        for e in [(a,b),(b,c),(c,a)]:
            counter[tuple(sorted(e))]+=1
            direction[e]+=1
    result=dict(vertices=len(set(keys)),triangles=len(tris),degenerate=degenerate,boundary_edges=sum(n==1 for n in counter.values()),nonmanifold_edges=sum(n>2 for n in counter.values()),winding_disagreements=sum(direction[(a,b)]!=direction[(b,a)] for a,b in counter),signed_volume_mm3=volume)
    return result
def stl_inspect(path):
    import struct
    data=path.read_bytes()
    n=struct.unpack_from('<I',data,80)[0]
    assert len(data)==84+50*n
    edges=Counter();directions=Counter();deg=0;volume=0.
    for i in range(n):
        v=struct.unpack_from('<12fH',data,84+50*i)
        a,b,c=[tuple(round(x,5) for x in v[j:j+3]) for j in (3,6,9)]
        va,vb,vc=V(*a),V(*b),V(*c)
        if len({a,b,c})<3 or (vb-va).cross(vc-va).Length<1e-10:
            deg+=1;continue
        volume+=va.dot(vb.cross(vc))/6
        for e in [(a,b),(b,c),(c,a)]:
            edges[tuple(sorted(e))]+=1;directions[e]+=1
    return dict(triangles=n,degenerate=deg,boundary_edges=sum(v==1 for v in edges.values()),nonmanifold_edges=sum(v>2 for v in edges.values()),winding_disagreements=sum(directions[(a,b)]!=directions[(b,a)] for a,b in edges),signed_volume_mm3=volume)
def export(p,out):
    case,cover,report=generate(p)
    out.mkdir(parents=True,exist_ok=True)
    case_print=case.rotate((0,0,0),(1,0,0),180).translate((0,0,Seat().housing_bottom))
    cover_print=cover.translate((0,0,-cover.BoundingBox().zmin))
    for name,model,printing in [('case',case,case_print),('cover',cover,cover_print)]:
        cq.exporters.export(model,str(out/(name+'.step')))
        path=out/(name+'-PRINT.stl')
        cq.exporters.export(printing,str(path),tolerance=.03,angularTolerance=.1)
        audit=stl_inspect(path)
        assert audit['boundary_edges']==audit['nonmanifold_edges']==audit['winding_disagreements']==audit['degenerate']==0,audit
        assert abs(audit['signed_volume_mm3']-model.Volume())/model.Volume()<.01
        report[name]=dict(valid=model.isValid(),solids=len(model.Solids()),faces=len(model.Faces()),volume_mm3=model.Volume(),mesh=audit,print_zmin=printing.BoundingBox().zmin,print_zmax=printing.BoundingBox().zmax)
    # STEP compound for inspection; separate STL files are the print orientation.
    cq.exporters.export(cq.Compound.makeCompound([case,cover]),str(out/'assembly.step'))
    (out/'validation.json').write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--out',type=Path,default=Path('out'))
    a.add_argument('--rows',type=int,default=2);a.add_argument('--columns',type=int,default=3)
    a.add_argument('--allowance',type=float,default=0)
    a.add_argument('--insert-diameter',type=float,default=5.6)
    args=a.parse_args()
    export(Pad(rows=args.rows,columns=args.columns,seat_allowance=args.allowance,insert_diameter=args.insert_diameter),args.out)
