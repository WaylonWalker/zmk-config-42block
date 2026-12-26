"""Native battery chamber and lobed access rim. Source Sketch1/5/6/12 and explicit fillets.
No original STEP or mesh inputs; compare separately using audit_battery.py.
"""
from dataclasses import dataclass,replace,asdict
import math
import cadquery as cq
from center_tools import Insert,insert_tool,valid
V=cq.Vector
@dataclass(frozen=True)
class Battery:
    width:float=32
    length:float=50
    depth:float=10
    radius:float=4
    extension:float=4
    extension_length:float=35
    extension_bottom:float=1
    # Sketch5 offset 2 mm around chamber, then Sketch6 outward .5.
    rim_offset:float=2
    seat_clearance:float=.5
    screw_y:float=32.5
    lobe_radius:float=6.75
    neck_x:float=9
    rim_depth:float=4
    rim_bevel:float=.2
    # Original positioned transform.
    datum_y:float=25
    datum_z:float=1
def arc(c,r,a,b,z):
    p=lambda t:V(c[0]+r*math.cos(t),c[1]+r*math.sin(t),z)
    return cq.Edge.makeThreePointArc(p(a),p((a+b)/2),p(b))
def line(a,b,z):
    return cq.Edge.makeLine(V(*a,z),V(*b,z))
def wire(edges):
    w=cq.Wire.assembleEdges(edges)
    assert w.IsClosed() and w.isValid()
    return w
def basic_chamber(p):
    r=p.radius;w=p.width;d=p.length
    f=cq.Sketch().rect(w,d).vertices().fillet(r)._faces.Faces()[0]
    return valid(cq.Solid.extrudeLinear(f.outerWire(),[],V(0,0,p.depth)),'chamber prism')
def extension_outline(p,z):
    # Piecewise analytic tangential outline of the Sketch12 added region.
    # Adjacent R4 convex and concave arcs connect the extension's +4 mm step.
    w,d,r,e=p.width/2,p.length/2,p.radius,p.extension
    assert 0<e<2*r
    xe=w+e; y0=-d; y1=d; yc=y0+p.extension_length-r
    dx=2*r-e
    dy=math.sqrt(4*r*r-dx*dx)
    c0=(xe-r,yc);c1=(w+r,yc+dy)
    a=math.atan2(dy,dx)
    es=[line((-w+r,y0),(xe-r,y0),z),arc((xe-r,y0+r),r,-math.pi/2,0,z),
        line((xe,y0+r),(xe,yc),z),arc(c0,r,0,a,z),
        arc(c1,r,a+math.pi,math.pi,z),line((w,yc+dy),(w,y1-r),z),
        arc((w-r,y1-r),r,0,math.pi/2,z),line((w-r,y1),(-w+r,y1),z),
        arc((-w+r,y1-r),r,math.pi/2,math.pi,z),line((-w,y1-r),(-w,y0+r),z),
        arc((-w+r,y0+r),r,math.pi,3*math.pi/2,z)]
    return wire(es)
def top_fillet(s,p):
    es=[e for e in s.Edges() if abs(e.BoundingBox().zmin-p.depth)<1e-6 and abs(e.BoundingBox().zmax-p.depth)<1e-6]
    return valid(s.fillet(p.radius,es),'R4 roof fillet')
def cavity(p=Battery(),extended=True):
    if not extended:return top_fillet(basic_chamber(p),p)
    # Complete native outline extrusion, exact R4 roof and vertical perimeter.
    # Lower 1 mm side extension transition is not included in this provisional
    # shape: the native outline is restricted to z>=1 then basic chamber added
    # beneath it. Original .5 chamfer and .5 fillets on that junction are future.
    upper=valid(cq.Solid.extrudeLinear(extension_outline(p,p.extension_bottom),[],V(0,0,p.depth-p.extension_bottom)),'extended chamber')
    upper=top_fillet(upper,p)
    base=basic_chamber(p).intersect(cq.Solid.makeBox(p.width+2,p.length+2,p.extension_bottom+.05,V(-p.width/2-1,-p.length/2-1,0)))
    s=valid(upper.fuse(base).clean(),'core and extension union')
    return s
def rim_outline(p,offset,z):
    # Source Sketch5: rectangle 36x54, neck 18 mm, tangent line to R6.75
    # screw lobe. Fillet4 R4 at shoulders; Sketch6 outward offset .5.
    # Solve source tangent line instead of replaying sampled perimeter points.
    w=p.width/2+p.rim_offset+offset; d=p.length/2+p.rim_offset+offset
    r=p.radius+offset; rbase=p.radius; rf=p.radius-offset
    # Original tangent from (neck_x, un-offset top edge) to lobe circle.
    k=(p.neck_x,p.length/2+p.rim_offset); C=(0,p.screw_y)
    dx=k[0];dy=k[1]-C[1];L=math.hypot(dx,dy)
    theta=math.atan2(dy,dx)+math.acos(p.lobe_radius/L)
    n=(math.cos(theta),math.sin(theta))
    rl=p.lobe_radius+offset
    # Concave circle center is at y=d+rf, x from tangent plane n·(Q-C)=rl+rf.
    cy=d+rf; cx=(rl+rf-n[1]*(cy-C[1]))/n[0]
    tangentA=(cx-rf*n[0],cy-rf*n[1])
    tangentB=(rl*n[0],C[1]+rl*n[1])
    # CCW around shape. Concave arc right shoulder from bottom to tangentA clockwise.
    es=[line((-w+r,-d),(w-r,-d),z),arc((w-r,-d+r),r,-math.pi/2,0,z),
        line((w,-d+r),(w,d-r),z),arc((w-r,d-r),r,0,math.pi/2,z),
        line((w-r,d),(cx,d),z),arc((cx,cy),rf,-math.pi/2,theta-math.pi,z),
        line(tangentA,tangentB,z),arc(C,rl,theta,math.pi-theta,z),
        line((-tangentB[0],tangentB[1]),(-tangentA[0],tangentA[1]),z),
        arc((-cx,cy),rf,-theta,-math.pi/2,z),line((-cx,d),(-w+r,d),z),
        arc((-w+r,d-r),r,math.pi/2,math.pi,z),line((-w,d-r),(-w,-d+r),z),
        arc((-w+r,-d+r),r,math.pi,3*math.pi/2,z)]
    return wire(es)
def rim(p=Battery()):
    s=valid(cq.Solid.extrudeLinear(rim_outline(p,p.seat_clearance,-p.rim_depth),[],V(0,0,p.rim_depth)),'lobed seat prism')
    es=[e for e in s.Edges() if abs(e.BoundingBox().zmin+p.rim_depth)<1e-6 and abs(e.BoundingBox().zmax+p.rim_depth)<1e-6]
    return valid(s.chamfer(p.rim_bevel,None,es),'0.2 lower rim chamfer')
def positioned(s,p):
    return s.rotate((0,0,0),(0,0,1),-90).translate((0,p.datum_y,p.datum_z))
def battery_cutter(p=Battery(),extended=True,include_original_insert=True):
    parts=[cavity(p,extended),rim(p)]
    if include_original_insert:parts.append(insert_tool(replace(Insert(),center_y=p.screw_y)))
    s=parts[0]
    for part in parts[1:]:s=valid(s.fuse(part).clean(),'battery feature union')
    return s
if __name__=='__main__':
    for extended in [False,True]:
        try:
            s=battery_cutter(extended=extended);print('battery',extended,s.Volume(),len(s.Faces()),flush=True);cq.exporters.export(s,f'battery-{extended}.step')
        except Exception as e:print('failed',extended,repr(e),flush=True)
