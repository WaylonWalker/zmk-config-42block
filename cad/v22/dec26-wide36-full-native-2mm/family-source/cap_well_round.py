"""Native 2D profile implementation of original cap-well rounding.
Exact analytic source layout, Sketch3 anti-spike, R4 normal vertical fillets and
R80 shallow thumb roundings. In source Onshape fillets allow edge overflow.
Where a real R4 cannot fit two adjacent short edges, solve tangent R4 arcs
in 2D rather than lowering radius or changing layout. All resulting surfaces
are true CAD lines/cylinders; no reference or mesh geometry used.
"""
import math,json
from dataclasses import dataclass
from pathlib import Path
import cadquery as cq,numpy as np
from layout_exact import build as layout
from thumb_cleanup import points as antispike_points
def norm(v):return float(np.linalg.norm(v))
def unit(v):return v/norm(v)
def L(v):return np.array([-v[1],v[0]])
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def turn(u,v):return math.atan2(cross(u,v),u@v)
def rot(v,a):return np.array([v[0]*math.cos(a)-v[1]*math.sin(a),v[0]*math.sin(a)+v[1]*math.cos(a)])
def V(p,z=0):return cq.Vector(float(p[0]),float(p[1]),z)
@dataclass(frozen=True)
class Well:
    cap_clearance: float=20
    vertical_fillet: float=4
    shallow_thumb_fillet: float=80
    floor: float=10.1
    top: float=28.35
def raw_polygon(p=Well(),keys=None,shift_x=0.):
    base=cq.Solid.makeBox(p.cap_clearance,p.cap_clearance,1,cq.Vector(-p.cap_clearance/2,-p.cap_clearance/2,0))
    boxes=[base.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0)) for k in (layout() if keys is None else keys)]
    trim=cq.Solid.extrudeLinear(cq.Wire.makePolygon([V((x[0]+shift_x,x[1])) for x in antispike_points()],close=True),[],cq.Vector(0,0,1))
    u=boxes[0].fuse(*boxes[1:],trim).clean();assert len(u.Solids())==1 and u.isValid()
    top=[f for f in u.Faces() if f.geomType()=='PLANE' and f.normalAt().z>.99 and abs(f.Center().z-1)<1e-6]
    assert len(top)==1 and len(top[0].innerWires())==0
    f=top[0]; ps=[np.array([v.X,v.Y]) for v in f.outerWire().Vertices()]
    # Verify order independently: each cyclic pair belongs to a native edge.
    for a,b in zip(ps,ps[1:]+ps[:1]):
        assert any(min(norm(np.array([e.startPoint().x,e.startPoint().y])-a)+norm(np.array([e.endPoint().x,e.endPoint().y])-b),norm(np.array([e.endPoint().x,e.endPoint().y])-a)+norm(np.array([e.startPoint().x,e.startPoint().y])-b))<1e-6 for e in f.Edges())
    # Counterclockwise boundary, stable start at first source coordinate.
    if sum(cross(a,b) for a,b in zip(ps,ps[1:]+ps[:1]))<0:ps=ps[::-1]
    return ps,f.Area()
def cleanup_acute(ps,shift_x=0.):
    # Source anti-spike Sketch3 removes both detached inner triangular fins;
    # source Fillet edge overflow removes the remaining 172° wall spike at
    # the right thumb/front-row overlap. The only feasible R4 continuation is
    # the intersection of its preceding and following native segment lines.
    arcs=[]
    for i in range(len(ps)):
        a,b,c,d=(ps[(i+j)%len(ps)] for j in (-1,0,1,2));theta=turn(unit(b-a),unit(c-b))
        if abs(theta)>math.radians(170):
            # Only the thumb source's concave acute reversal is eligible.
            assert theta<0 and b[0]>90+shift_x and b[0]<96+shift_x and -2<b[1]<2
            u=b-a;v=d-c;t=np.linalg.solve(np.column_stack([u,-v]),c-a)[0];q=a+t*u
            assert 0<t<1 and abs(turn(unit(q-a),unit(d-q)))<math.radians(100)
            print('edge-overflow acute trim',b.tolist(),c.tolist(),q.tolist(),flush=True)
            assert i!=len(ps)-1
            return ps[:i]+[q]+ps[i+2:],dict(removed_vertices=[b.tolist(),c.tolist()],intersection=q.tolist(),method='exact line intersection at acute thumb edge overflow')
    raise ValueError('expected source acute thumb vertex not found')
def arc(a,b,c,theta):
    # a,b end points, c center, signed rotation theta. Use true circular arc.
    m=c+rot(a-c,theta/2)
    return cq.Edge.makeThreePointArc(V(a),V(m),V(b))
def profile(p=Well(),keys=None,shift_x=0.):
    ps,area=raw_polygon(p,keys,shift_x);ps,acute=cleanup_acute(ps,shift_x);n=len(ps)
    turns=[turn(unit(ps[i]-ps[i-1]),unit(ps[(i+1)%n]-ps[i])) for i in range(n)]
    radii=[p.shallow_thumb_fillet if abs(math.degrees(t))<12 else p.vertical_fillet for t in turns]
    groups={};used=set();rows=[]
    for i in range(n):
        j=(i+1)%n
        if j==0:continue
        a,b,c,d=ps[i-1],ps[i],ps[j],ps[(j+1)%n]
        u,v,w=unit(b-a),unit(c-b),unit(d-c)
        r,r2=radii[i],radii[j];d1=r*math.tan(abs(turns[i])/2);d2=r2*math.tan(abs(turns[j])/2);h=norm(c-b)
        if d1+d2>h+1e-6:
            # Original step offset 4mm is shorter than two R4 full tangent
            # lengths. Source rolling fillet overflows the intervening edge.
            # Two radius-R opposite arcs meet tangentially exactly midway.
            assert abs(float(u@w)-1)<1e-8 and abs(float(u@v))<1e-8 and abs(r-r2)<1e-8 and turns[i]*turns[j]<0,(i,j,h,d1,d2)
            sign=1 if turns[i]>0 else -1
            theta=math.acos(1-h/(2*r));run=r*math.sin(theta)
            start=b-u*run;mid=(b+c)/2;end=c+w*run
            c1=start+L(u)*r*sign;c2=end-L(w)*r*sign
            assert abs(norm(mid-c1)-r)<1e-7 and abs(norm(mid-c2)-r)<1e-7
            groups[i]=(start,end,[arc(start,mid,c1,sign*theta),arc(mid,end,c2,-sign*theta)])
            used.update((i,j));rows.append(dict(type='S-fillet overflow',vertices=[i,j],radius_mm=r,step_mm=h,arc_angle_deg=math.degrees(theta)))
    for i,b in enumerate(ps):
        if i in used:continue
        u=unit(b-ps[i-1]);v=unit(ps[(i+1)%n]-b);theta=turns[i];r=radii[i];t=r*math.tan(abs(theta)/2)
        a=b-u*t;z=b+v*t;c=a+L(u)*r*(1 if theta>0 else -1)
        assert abs(norm(z-c)-r)<1e-7
        groups[i]=(a,z,[arc(a,z,c,theta)])
        rows.append(dict(type='native tangent fillet',vertex=i,radius_mm=r,angle_deg=math.degrees(theta)))
    order=sorted(groups);edges=[]
    for idx,i in enumerate(order):
        _,prev_end,_=groups[order[idx-1]]
        a,z,es=groups[i]
        gap=norm(a-prev_end)
        if gap>1e-7:
            # Adjacent group connecting line must be in original forward path direction.
            # Negative overlap is not silently clipped.
            prev=order[idx-1]; last=(prev+1)%n if prev in used else prev
            u=unit(ps[(last+1)%n]-ps[last])
            assert (a-prev_end)@u>-1e-7,(i,prev,a.tolist(),prev_end.tolist())
            edges.append(cq.Edge.makeLine(V(prev_end),V(a)))
        edges.extend(es)
    w=cq.Wire.assembleEdges(edges);assert w.IsClosed() and w.isValid()
    f=cq.Face.makeFromWires(w);assert f.isValid()
    print('rounded native profile',len(edges),len(rows),f.Area(),'raw',area,flush=True)
    return f,dict(raw_area_mm2=area,rounded_area_mm2=f.Area(),raw_vertices=len(ps)+1,analytic_edges=len(edges),acute=acute,fillets=rows)
def tool(p=Well(),keys=None,shift_x=0.):
    f,report=profile(p,keys,shift_x)
    w=f.outerWire().translate((0,0,p.floor));s=cq.Solid.extrudeLinear(w,[],cq.Vector(0,0,p.top-p.floor))
    assert s.isValid() and len(s.Solids())==1
    return s,report
def main():
    R=Path(__file__).parent;out=R/'thumb-cleanup-probe';out.mkdir(exist_ok=True)
    s,r=tool();cq.exporters.export(s,str(out/'rounded-well-cutter.step'));cq.exporters.export(s,str(out/'rounded-well-cutter.stl'),tolerance=.015,angularTolerance=.1)
    (out/'rounded-profile-proof.json').write_text(json.dumps(r,indent=2))
if __name__=='__main__':main()
