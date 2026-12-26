"""Source-native original anti-spike feature precursor (Sketch3 / Extrude2 / Mirror1 / Boolean2).
Original constrained six-line sketch evaluated in XY; no imported reference shape.
Cap-clearance floor (z=10.1) retained, no lower switch-seat changes.
"""
import cadquery as cq, json
from pathlib import Path
from dataclasses import dataclass
from layout_exact import build as layout
# Evaluated original Sketch3 dimensioned lines (mm): seed point, direction, trim parameter.
LINES=[
(59.900814266081674,-3.5163301550863546,.9702957262759963,.24192189559966862,-15.949154217056772),
(75.60677635113527,-1.9662056295453477,.9958996726183181,.09046459019266542,-14.988566605889977),
(86.41020869569183,-.9730038915269309,.9945218953682727,.1045284632676591,-.8351379296727072),
(87.03134976540353,-6.882766406249673,-.03489949670250081,-.9993908270190958,-6.000713671762947),
(76.87670892472044,-13.925109238054224,-.9945218953682728,-.10452846326765812,-10.000000000000021),
(60.86055854207432,-12.921504461066572,-.9474946408601843,.31977164593070206,-6.407351732830789)]
@dataclass(frozen=True)
class ThumbCleanup:
    cap_floor: float=10.1
    overcut_top: float=28.35
    vertical_radius: float=4
def points():
 return [(x+u*a,y+v*a) for x,y,u,v,a in LINES]
def anti_spike(p=ThumbCleanup()):
    w=cq.Wire.makePolygon([cq.Vector(x,y,p.cap_floor) for x,y in points()],close=True)
    s=cq.Solid.extrudeLinear(w,[],cq.Vector(0,0,p.overcut_top-p.cap_floor));assert s.isValid()
    return s
def cut(s,side,p=ThumbCleanup()):
    t=anti_spike(p)
    if side=='left':t=t.mirror('YZ')
    before=s.Volume();r=s.cut(t).clean()
    assert r.isValid() and len(r.Solids())==1
    return r,dict(feature='Source Sketch3 antispike cut to cap floor',side=side,removed_mm3=before-r.Volume(),valid=True,solids=1)
def vertical_edges(s,p=ThumbCleanup()):
    selected=[]
    for e in s.Edges():
        b=e.BoundingBox()
        # Native vertical cap edges from the cap floor, not lower switch pockets.
        if e.geomType()=='LINE' and (e.startPoint()-e.endPoint()).cross(cq.Vector(0,0,1)).Length<1e-6 and abs(min(e.startPoint().z,e.endPoint().z)-p.cap_floor)<1e-6 and b.zmax>p.cap_floor+1:
            selected.append(e)
    return selected
def trial():
    R=Path(__file__).parent;out=R/'thumb-cleanup-probe';out.mkdir(exist_ok=True)
    s=cq.importers.importStep(str(R/'right-exact-proof/right-upper-seats.step')).solids().val()
    c,stage=cut(s,'right');print(stage,flush=True)
    cq.exporters.export(c,str(out/'antispike.step'))
    cq.exporters.export(c,str(out/'antispike.stl'),tolerance=.03,angularTolerance=.15)
    pts=[]
    es=vertical_edges(c)
    for i,e in enumerate(es):pts.append(dict(i=i,x=e.Center().x,y=e.Center().y,z0=e.BoundingBox().zmin,z1=e.BoundingBox().zmax,len=e.Length()))
    print(json.dumps(pts,indent=2),flush=True)
    (out/'edges.json').write_text(json.dumps(pts,indent=2))
    (out/'antispike-stage.json').write_text(json.dumps(stage,indent=2))
    try:
        f=c.fillet(4,es)
        print('all vertical group',f.isValid(),len(f.Solids()),f.Volume(),flush=True)
        if f.isValid() and len(f.Solids())==1:
            cq.exporters.export(f,str(out/'all-fillets.step'))
    except Exception as ex: print('all vertical fillet failed',str(ex),flush=True)
if __name__=='__main__':trial()
