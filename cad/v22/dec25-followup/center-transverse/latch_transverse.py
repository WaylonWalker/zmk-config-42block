"""Exact native re-construction of the eight R0.5 distal latch corner octants.
Source planar chamfer/fillet corners determine centers analytically; no native
or reference face is copied. Each original native pole patch is replaced by
same analytic sphere sector with transverse parameter axis, using exact CSG.
"""
from latch import build as source_latch
from battery import *
def build(width=30,r=.5,length=50):
    s=source_latch(width,r,length)
    # Source theoretical YZ chamfer corners, R*tan(22.5deg) tangent setback.
    k=r*math.tan(math.pi/8);dy=(length-50)/2
    corners=[(-29+k-dy,3.5-r,math.pi/2,3*math.pi/4),(-29.5+r-dy,3-k,3*math.pi/4,math.pi),
             (-29.5+r-dy,2.5+k,math.pi,5*math.pi/4),(-29+k-dy,2+r,5*math.pi/4,3*math.pi/2)]
    for sign in [-1,1]:
      x=sign*(width/2-r)
      for y,z,a,b in corners:
        mid=(a+b)/2;axis=V(0,math.cos(mid+math.pi/2),math.sin(mid+math.pi/2))
        C=V(x,y,z);k2=3*r
        pts=[C,V(x,y+k2*math.cos(a),z+k2*math.sin(a)),V(x,y+k2*math.cos(b),z+k2*math.sin(b))]
        w=cq.Wire.makePolygon(pts,close=True)
        clip=valid(cq.Solid.extrudeLinear(w,[],V(sign*2*r,0,0)),'source corner wedge')
        sphere=cq.Solid.makeSphere(r,C,dir=axis,angleDegrees1=-90,angleDegrees2=90)
        patch=valid(sphere.intersect(clip).clean(),'transverse distal sphere patch')
        # Within this convex corner wedge, the original fillet is exactly the
        # source sphere sector. Remove ONLY that volume, then recreate with
        # same sphere radius/center and reoriented parameter poles.
        before=s.Volume()
        bare=valid(s.cut(clip).clean(),'native corner wedge subtraction')
        s=valid(bare.fuse(patch).clean(),'native transverse sphere union')
        assert abs(s.Volume()-before)<1e-5,(s.Volume(),before)
        print('sphere sector',sign,y,z,'delta volume',s.Volume()-before,flush=True)
    return s
if __name__=='__main__':
 old=source_latch();new=build()
 a=old.cut(new);b=new.cut(old)
 print('latch comparison',old.Volume(),new.Volume(),a.Volume(),b.Volume(),a.isValid(),b.isValid(),flush=True)
 cq.exporters.export(new,'transverse-latch.step');cq.exporters.export(new,'transverse-latch.stl',tolerance=.025,angularTolerance=.1)
 from mesh_audit import mesh_audit
 print('mesh',mesh_audit('transverse-latch.stl'),flush=True)
