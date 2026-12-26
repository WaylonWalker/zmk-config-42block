"""Socket wall draft experiment, native 2D dimensioned feature sketch.
Outer polygon from original FeatureScript Sketch 5 dimensions. Inner polygon
is true uniform sketch offset, with its own fillets and central rotated
retaining slot. No reference STEP accessed during generation.
Not yet accepted as an exact full socket tool.
"""
from serial_ops import fuse,cut,intersect
import cadquery as cq, numpy as np, math
from dataclasses import dataclass
from cadquery.selectors import NearestToPointSelector
@dataclass(frozen=True)
class Socket:
    wall:float=.5
    z_bottom:float=-6.65
    z_top:float=2.55
    core_top:float=2.35
    right_x:float=9.
    left_x:float=-9.5
    left_y0:float=.79
    left_y1:float=5.49
    right_y0:float=2.58
    right_y1:float=7.28
    notch_x:float=-6.31
    diagonal_start_x:float=-1.61
    diagonal_angle_deg:float=40.
    notch_angle_deg:float=.5
    outer_r:float=.5
    outer_top_r:float=1.
    inner_r:float=.5
    inner_top_r:float=.7
    center_outer_r:float=1.9939
    center_inner_r:float=1.5
    slot_width:float=2.
    slot_length:float=4.
    slot_direction_deg:float=120.
def vertices(p):
    d=(p.right_y0-p.left_y0)/math.tan(math.radians(p.diagonal_angle_deg))
    nx=p.notch_x+(p.right_y1-p.left_y1)*math.tan(math.radians(p.notch_angle_deg))
    return [(p.left_x,p.left_y0),(p.diagonal_start_x,p.left_y0),(p.diagonal_start_x+d,p.right_y0),(p.right_x,p.right_y0),(p.right_x,p.right_y1),(nx,p.right_y1),(p.notch_x,p.left_y1),(p.left_x,p.left_y1)]
def inward_offset(points,wall):
    # Exact line offset / analytic miter intersections, not sampled vertex coordinates.
    p=np.array(points);v=np.roll(p,-1,axis=0)-p;v/=np.linalg.norm(v,axis=1)[:,None]
    n=np.stack([-v[:,1],v[:,0]],axis=1);q=p+wall*n;out=[]
    for i in range(len(p)):
        j=(i-1)%len(p);u=np.linalg.solve(np.stack([v[j],-v[i]],axis=1),q[i]-q[j]);out.append(tuple(q[j]+u[0]*v[j]))
    return out
def rounded_polygon(points,rs,z,top):
    face=cq.Sketch().polygon(points)._faces.Faces()[0]
    for i,r in rs.items():
        if r>0:
            pt=cq.Vector(*points[i],0)
            v=min(face.Vertices(),key=lambda v:(v.Center()-pt).Length)
            assert (v.Center()-pt).Length<1e-5
            face=face.fillet2D(r,[v])
            assert face.isValid()
    w=face.outerWire().translate((0,0,z))
    return cq.Solid.extrudeLinear(w,[],cq.Vector(0,0,top-z))
def build(p=Socket()):
    a=vertices(p);b=inward_offset(a,p.wall)
    # Separate nominal wall outlines; small joining blends at central/peg features applied later.
    outer=rounded_polygon(a,{0:p.outer_r,3:p.outer_r,4:p.outer_r,5:p.outer_top_r,6:p.outer_r,7:p.outer_r},p.z_bottom,p.z_top)
    inner=rounded_polygon(b,{0:p.inner_r,2:p.inner_r,3:p.inner_r,4:p.inner_r,5:p.inner_top_r,6:p.inner_r,7:p.inner_r},p.z_bottom-.01,p.core_top)
    V=cq.Vector
    circle_out=cq.Solid.makeCylinder(p.center_outer_r,p.z_top-p.z_bottom,V(0,0,p.z_bottom))
    circle_in=cq.Solid.makeCylinder(p.center_inner_r,p.core_top-p.z_bottom+.01,V(0,0,p.z_bottom-.01))
    angle=math.radians(p.slot_direction_deg);t=(math.cos(angle),math.sin(angle));u=(-t[1],t[0]);w=p.slot_width/2
    points=[(-u[0]*w,-u[1]*w),(t[0]*p.slot_length-u[0]*w,t[1]*p.slot_length-u[1]*w),(t[0]*p.slot_length+u[0]*w,t[1]*p.slot_length+u[1]*w),(u[0]*w,u[1]*w)]
    slot=rounded_polygon(points,{},p.z_bottom-.01,p.core_top)
    outer=fuse(outer,circle_out).clean()
    inner=fuse(inner,circle_in,slot).clean()
    assert outer.isValid() and inner.isValid()
    return outer,inner
if __name__=='__main__':
    import sys
    out=__import__('pathlib').Path(sys.argv[1]);out.mkdir(exist_ok=True)
    outer,inner=build()
    for n,s in [('socket-outer',outer),('socket-retainer-core',inner),('socket-wall-experiment',cut(outer,inner).clean())]:
        assert s.isValid();cq.exporters.export(s,str(out/(n+'.step')));print(n,'solids',len(s.Solids()),'volume',s.Volume(),flush=True)
