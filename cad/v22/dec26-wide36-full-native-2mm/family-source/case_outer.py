"""Source-native Porta John outer blank. No CAD, mesh, or point-cloud imports.

FeatureScript source: original full Porta John Pasted text (2)(10).txt.
Sketch1 -> Extrude1; Sketch104/105 -> Revolve3, Transform73, Extrude81,
Mirror7, Boolean36, Fillet25, Fillet1, Chamfer1, Fillet2.
Reference STLs/STEP are not required. This is pre-switch, pre-three-part seam.
"""
from dataclasses import asdict, dataclass, replace
from pathlib import Path
import cadquery as cq
import json, math
@dataclass(frozen=True)
class Outer:
    half_width: float=180
    back_y: float=77
    front_y: float=-48
    wrist_depth: float=60
    palm_tip_width: float=70
    palm_root_width: float=85
    height: float=23
    wrist_start_radius: float=40
    wrist_tangent_radius: float=80
    wrist_revolve_radius: float=60
    wrist_rim_radius: float=140
    wrist_center_x: float=135
    wrist_center_y: float=-40
    wrist_lift: float=1
    blend_radius: float=20
    outside_corner_radius: float=15
    chamfer: float=4
    chamfer_fillet: float=2

def check(s,label,stages):
    assert len(s.Solids())==1 and s.isValid(), label
    stages.append(dict(feature=label,valid=True,solids=1,volume_mm3=s.Volume(),faces=len(s.Faces())))
    return s

def uniq(es):
    out=[]
    for e in es:
        if not any(e.isSame(o) for o in out): out.append(e)
    return out

def outer_walls(s):
    return [f for f in s.Faces() if abs(f.BoundingBox().zmin)<1e-6 and f.BoundingBox().zmax>1e-6]

def outer_perimeter(s):
    return uniq([e for f in outer_walls(s) for e in f.Edges() if e.BoundingBox().zmin>1e-6])

def outline(p):
    w=p.half_width; a=w-p.palm_tip_width; b=w-p.palm_root_width
    y=p.front_y; d=y-p.wrist_depth
    return [(-w,p.back_y),(w,p.back_y),(w,d),(a,d),(b,y),(-b,y),(-a,d),(-w,d)]

def wrist_tool(p):
    # Sketch104 arc is a 60mm circle tangent to the 45-degree terminal straight line.
    # In radial coordinates measured from Sketch105 axis, start r=40,z=23, tangent r=80.
    # Extrude81 trims the revolve to the front plane.
    radius=p.wrist_revolve_radius
    r0=p.wrist_start_radius; r1=p.wrist_tangent_radius; r2=p.wrist_rim_radius
    cx=r1-radius/math.sqrt(2); cz=p.height-math.sqrt(radius**2-(r0-cx)**2)
    z=lambda x:cz+math.sqrt(radius**2-(x-cx)**2)
    mid=(r0+r1)/2
    t=(cq.Workplane('XZ').moveTo(r0,z(r0)).threePointArc((mid,z(mid)),(r1,z(r1)))
       .lineTo(r2,z(r1)-(r2-r1)).lineTo(r2,p.height+100).lineTo(r0,p.height+100).close()
       .revolve(180,(0,0),(0,1)).val().rotate((0,0,0),(0,0,1),180)
       .translate((p.wrist_center_x,p.wrist_center_y,p.wrist_lift)))
    trim=cq.Solid.makeBox(2*p.half_width+40, 300, 200,
                         cq.Vector(-p.half_width-20,p.front_y-300,-50))
    return t.intersect(trim)

def build(p=Outer()):
    stages=[]
    s=check(cq.Workplane('XY').polyline(outline(p)).close().extrude(p.height).val(),'dimensioned extrude',stages)
    t=wrist_tool(p)
    assert t.isValid()
    s=check(s.cut(t,t.mirror('YZ')).clean(),'revolved wrist subtract and mirror',stages)
    edges=[e for e in s.Edges() if e.geomType()=='BSPLINE' and abs(e.BoundingBox().zmin-p.height)<1e-6 and abs(e.BoundingBox().zmax-p.height)<1e-6]
    assert len(edges)==2,'expected two wrist transition edges'
    s=check(s.fillet(p.blend_radius,edges),'R20 wrist transition fillets',stages)
    s=check(cq.Workplane(obj=s).edges('|Z').fillet(p.outside_corner_radius).val(),'R15 outside corner fillets',stages)
    edges=outer_perimeter(s); assert len(edges)>0
    s=check(s.chamfer(p.chamfer,None,edges),'4mm continuous top perimeter chamfer',stages)
    # Identify top faces via upward normals (flat, revolved and wrist-blend faces)
    # and both chamfer rings, excluding inter-face seams in the top itself.
    lower=outer_perimeter(s)
    tops=[f for f in s.Faces() if f.normalAt().z>.87]
    upper=[e for e in uniq([e for f in tops for e in f.Edges()])
       if sum(any(e.isSame(fe) for fe in f.Edges()) for f in tops)==1]
    assert len(lower)==len(upper)>0, (len(lower),len(upper))
    s=check(s.fillet(p.chamfer_fillet,lower+upper),'R2 both chamfer boundaries',stages)
    return s, stages

def main():
    out=Path(__file__).resolve().parent/'deliver';out.mkdir(exist_ok=True)
    p=Outer();s,stages=build(p)
    for name,part in [('native-outer-stock',s),('palm-curve-coupon',s.intersect(cq.Solid.makeBox(50,40,30,cq.Vector(110,-105,0))))]:
        assert part.isValid() and len(part.Solids())==1
        cq.exporters.export(part,str(out/(name+'.step')))
        cq.exporters.export(part,str(out/(name+'.stl')),tolerance=.03,angularTolerance=.15)
    edits=[]
    for variant in (replace(p,half_width=181),replace(p,wrist_revolve_radius=62)):
        part,st=build(variant)
        edits.append({'parameters':asdict(variant),'stages':st,'volume_delta_mm3':part.Volume()-s.Volume()})
        assert abs(edits[-1]['volume_delta_mm3'])>.1
    (out/'feature-proof.json').write_text(json.dumps(dict(params=asdict(p),stages=stages,variant_checks=edits),indent=2))
    print('native outer and sample generated; 2 real parameter variants passed',flush=True)
if __name__=='__main__':main()
