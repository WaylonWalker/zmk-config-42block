"""Independent exact planar section witness of pre-existing native STEP engraving.
No producer or coupon regeneration. Expected 2D stroke geometry transcribed from
the separately pinned compact.py source, with exact dimensions and transforms.
"""
import math
import cadquery as cq
from cadquery import Vector as V
W,H,T=2.8,4.4,.86
SEG={'a':(0,H-T,W,H),'b':(W-T,H/2,W,H),'c':(W-T,0,W,H/2),'d':(0,0,W,T),'e':(0,0,T,H/2),'f':(0,H/2,T,H),'g':(0,H/2-T/2,W,H/2+T/2)}
NUM={'0':'abcdef','2':'abged','4':'fgbc','5':'afgcd','6':'afgecd','9':'abfgcd'}
def rect(x0,y0,x1,y1):return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def diag(a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy);px,py=-dy/l*T/2,dx/l*T/2
    return [(a[0]+px,a[1]+py),(b[0]+px,b[1]+py),(b[0]-px,b[1]-py),(a[0]-px,a[1]-py)]
def glyph(c):
    if c in NUM: return [rect(*SEG[i])for i in NUM[c]]
    if c=='R':return [rect(*SEG[i])for i in 'abfge']+[diag((T/2,H/2),(W-T/2,T/2))]
    if c=='N':return [rect(0,0,T,H),rect(W-T,0,W,H),diag((T/2,H-T/2),(W-T/2,T/2))]
    raise ValueError('unknown glyph')
def expected(lines,is_side):
    gap=.9;total=len(lines)*H+(len(lines)-1)*gap
    cx=6.025 if is_side else -13.9;cy=.25 if is_side else 0.
    out=[]
    for j,t in enumerate(lines):
        width=len(t)*W+(len(t)-1)*gap
        for i,c in enumerate(t):
            dx=i*(W+gap)-width/2;dy=total/2-H-j*(H+gap)
            out.append([[(cx-(y+dy),cy+x+dx)for x,y in poly]for poly in glyph(c)])
    return out
def face(poly,z):
    return cq.Face.makeFromWires(cq.Wire.makePolygon([V(x,y,z)for x,y in poly]+[V(*poly[0],z)]))
def glyph_face(polys,z):
    fs=[face(p,z)for p in polys]
    q=fs[0].fuse(*fs[1:]).clean()
    assert len(q.Faces())>=1
    return q
def shape_area(q):return sum(f.Area()for f in q.Faces())
def prove(step,lines,is_side):
    q=cq.importers.importStep(str(step)).val()
    assert q.isValid() and len(q.Solids())==1
    polys=expected(lines,is_side);pts=[p for g in polys for w in g for p in w]
    x0=min(p[0]for p in pts);x1=max(p[0]for p in pts);y0=min(p[1]for p in pts);y1=max(p[1]for p in pts)
    region=rect(x0-.15,y0-.15,x1+.15,y1+.15)
    layers=[]
    for z,engraved in [(22.45,False),(22.55,True),(22.75,True),(22.95,True)]:
        domain=face(region,z)
        material=domain.intersect(q)
        missing=domain.cut(material)
        intended=cq.Compound.makeCompound([glyph_face(p,z)for p in polys]) if engraved else None
        if intended is not None:
            extra=shape_area(missing.cut(intended));omitted=shape_area(intended.cut(missing))
        else:extra=shape_area(missing);omitted=0
        area=shape_area(missing)
        assert extra<1e-5 and omitted<1e-5,(z,extra,omitted)
        assert abs(area-(shape_area(intended) if engraved else 0))<1e-5
        layers.append(dict(z_mm=z,expected_engraved=engraved,actual_void_mm2=area,extra_void_mm2=extra,missing_expected_void_mm2=omitted))
    return dict(scope='Exact planar BRep section witness on archived part and source-stroke layout at four depths; no regenerated solid, no full volume/guard or STEP roundtrip qualification',glyph_count=len(polys),layers=layers)
