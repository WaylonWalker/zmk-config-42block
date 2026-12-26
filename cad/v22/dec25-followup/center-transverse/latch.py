"""Native front retention tongue cavity from source Sketch8/9/10,
45° chamfer sequence and R0.5 corner rounds. Side joins provisional.
"""
from battery import *
def build(width=30,round_r=.5,length=50):
    # Authored theoretical 45° chamfer corners in (Y,Z), not sampled profile.
    # Reference confirms the round tangent setbacks = R*tan(22.5°).
    yz=[(-27.5,0),(-27.5,1.5),(-28,2),(-29,2),(-29.5,2.5),(-29.5,3),
        (-29,3.5),(-27,3.5),(-25,5.5),(-25,6.0),(-24,6.0),(-24,0)]
    x=-width/2;pts=[V(x,y-(length-50)/2,z) for y,z in yz]
    face=cq.Face.makeFromWires(cq.Wire.makePolygon(pts,close=True))
    for p in pts[1:9]:
        v=min(face.Vertices(),key=lambda v:(v.Center()-p).Length)
        assert (v.Center()-p).Length<1e-6
        face=face.fillet2D(round_r,[v]);assert face.isValid()
    s=valid(cq.Solid.extrudeLinear(face.outerWire(),[],V(width,0,0)),'native latch profile')
    # End edge fillets on the exposed front profile, not hidden overlap.
    es=[]
    for e in s.Edges():
        b=e.BoundingBox()
        if abs(b.xmin-b.xmax)<1e-6 and abs(abs(b.xmin)-width/2)<1e-6 and b.ymin<-length/2-.00001 and b.zmin>1e-6:
            es.append(e)
    print('latch end edges',len(es),flush=True)
    try:
        t=valid(s.fillet(round_r,es),'native latch side rounds');return t
    except Exception as e:
        print('end rounds failed',repr(e),flush=True);return s
def battery_with_latch(p=Battery(),original_insert=True):
    return valid(battery_cutter(p,include_original_insert=original_insert).fuse(build(width=p.width-2,length=p.length)).clean(),'battery + native latch union')
if __name__=='__main__':
    s=build();cq.exporters.export(s,'latch.step')
    c=battery_cutter();q=valid(c.fuse(s).clean(),'latch union')
    print('added latch',q.Volume()-c.Volume(),flush=True);cq.exporters.export(q,'battery-latch.step')
