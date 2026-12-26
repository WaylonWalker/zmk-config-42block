"""Exact same analytic source R4 roof via native oriented sphere/cylinder/torus.
Transverse sphere axes keep poles outside trimmed convex spherical octants.
No mesh alteration, no copied reference surfaces. Compare to prior generated
analytic native cavity before accepting.
"""
from battery import *
def quarter_cylinder(a,b,n,r,z):
    # a,b = ordered centerline endpoints in top outline; n unit outward normal.
    a=V(*a,z);b=V(*b,z);n=V(*n,0);up=V(0,0,1)
    e=[cq.Edge.makeLine(a,a+r*n),cq.Edge.makeThreePointArc(a+r*n,a+r/math.sqrt(2)*(n+up),a+r*up),cq.Edge.makeLine(a+r*up,a)]
    w=cq.Wire.assembleEdges(e)
    return valid(cq.Solid.extrudeLinear(w,[],b-a),'native roof quarter cylinder')
def sphere_sector(c,a,b,r,z):
    # On every convex sector the horizontal transverse axis is 90° from
    # angular midpoint; neither parameter pole lies within actual wedge.
    mid=(a+b)/2;axis=V(math.cos(mid+math.pi/2),math.sin(mid+math.pi/2),0)
    s=cq.Solid.makeSphere(r,V(*c,z),dir=axis,angleDegrees1=-90,angleDegrees2=90)
    k=3*r
    p=[V(*c,z),V(c[0]+k*math.cos(a),c[1]+k*math.sin(a),z),V(c[0]+k*math.cos(b),c[1]+k*math.sin(b),z)]
    w=cq.Wire.makePolygon(p,close=True);clip=cq.Solid.extrudeLinear(w,[],V(0,0,r+.01))
    return valid(s.intersect(clip).clean(),'transverse pole sphere sector')
def concave_roof(c,ang,r,z):
    # Source concave R4 arc's inward roof offset rises from radius r to 2r.
    # True native toroidal sector from quarter circle radial profile.
    a=2*r-r/math.sqrt(2);b=z+r/math.sqrt(2)
    w=(cq.Workplane('XZ').moveTo(r,z).lineTo(2*r,z).lineTo(2*r,z+r).threePointArc((a,b),(r,z)).close())
    s=valid(w.revolve(math.degrees(ang),(0,0),(0,1)).val(),'native concave toroidal sector')
    return s.rotate((0,0,0),(0,0,1),180).translate((c[0],c[1],0))
def roof(p=Battery()):
    r=p.radius;z=p.depth-r;w=p.width/2;d=p.length/2;e=p.extension;xe=w+e
    y0=-d;y1=d;yc=y0+p.extension_length-r
    dx=2*r-e;dy=math.sqrt(4*r*r-dx*dx);a=math.atan2(dy,dx)
    c0=(xe-r,yc);c1=(w+r,yc+dy)
    # Core inner outline: convex arcs collapse to centers, concave arc expands
    # to radius 2r. Actual offset of authored rounded outline.
    A=(-w+r,y0+r);B=(xe-r,y0+r);C=c0;D=(w-r,yc+dy);E=(w-r,y1-r);F=(-w+r,y1-r)
    ed=[line(A,B,z),line(B,C,z),arc(c1,2*r,a+math.pi,math.pi,z),line(D,E,z),line(E,F,z),line(F,A,z)]
    core=valid(cq.Solid.extrudeLinear(wire(ed),[],V(0,0,r)),'roof flat core')
    parts=[core]
    for a0,b0,n in [(A,B,(0,-1)),(B,C,(1,0)),(D,E,(1,0)),(E,F,(0,1)),(F,A,(-1,0))]:
       parts.append(quarter_cylinder(a0,b0,n,r,z))
    for c,aa,bb in [(A,math.pi,1.5*math.pi),(B,-math.pi/2,0),(C,0,a),(E,0,math.pi/2),(F,math.pi/2,math.pi)]:
       parts.append(sphere_sector(c,aa,bb,r,z))
    parts.append(concave_roof(c1,a,r,z))
    s=parts[0]
    # All parts are exact same geometry as source swept round perimeter;
    # mating planes touch with no shared positive volume.
    for i,t in enumerate(parts[1:],1):s=valid(s.fuse(t).clean(),f'roof primitive union {i}')
    return s
def cavity_transverse(p=Battery()):
    z=p.depth-p.radius
    lower=valid(cq.Solid.extrudeLinear(extension_outline(p,p.extension_bottom),[],V(0,0,z-p.extension_bottom)),'lower extended prism')
    base=basic_chamber(p).intersect(cq.Solid.makeBox(p.width+2,p.length+2,p.extension_bottom+.05,V(-p.width/2-1,-p.length/2-1,0)))
    s=valid(lower.fuse(base,roof(p)).clean(),'exact transverse roof cavity')
    return s
if __name__=='__main__':
 s=cavity_transverse();orig=cavity();print('candidate volume',s.Volume(),'original generated',orig.Volume(),flush=True)
 a=orig.cut(s);b=s.cut(orig)
 print('native comparison',a.Volume(),b.Volume(),a.isValid(),b.isValid(),flush=True)
 cq.exporters.export(s,'transverse-cavity.step')
 cq.exporters.export(s,'transverse-cavity.stl',tolerance=.025,angularTolerance=.1)
 from mesh_audit import mesh_audit
 print('mesh',mesh_audit('transverse-cavity.stl'),flush=True)
