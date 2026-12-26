"""Native CAD standard cap candidate. No original or prior geometry imported.
Retains v17 smooth outer profile estimates; uses an actual 2 mm offset shell
and a native inner-roof fillet. No manufacturing release claimed.
"""
import cadquery as cq
import math,sys,time
from pathlib import Path
from dataclasses import dataclass
@dataclass(frozen=True)
class Params:
    stem_width: float=1.42
    stem_length: float=4.1
    boss_radius: float=2.7
    roof_blend: float=1.0
    bottom_blend: float=.9
def rounded(z,h,r):
    return cq.Sketch().rect(2*h,2*h).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((0,0,z))
def loft(rows):
    return cq.Solid.makeLoft([rounded(*row) for row in rows])
def sphere(r):
    # Geometrically identical sphere, with native surface parameter poles
    # moved outside the trimmed cap. No mesh modification.
    return cq.Solid.makeSphere(r,(0,0,34.8),dir=(0,1,0),angleDegrees1=-90,angleDegrees2=90)
def check(a,name):
    assert a.isValid() and len(a.Solids())==1,name
    print(name,'valid',flush=True)
    return a
def cap(p=Params()):
    # Inherited measured smooth loft: original endpoints 18 mm/R4 at Z=-2,
    # 14.5 mm/R6 at Z=5.65; intermediate rows approximate original tangent loft.
    outer=[(-2,9,4),(-1,8.958,4.051),(0,8.839,4.193),(2,8.413,4.693),(3.4,8.004,5.159),(4.79,7.546,5.673),(5.65,7.25,6),(7,6.72,6.3)]
    a=check(loft(outer).cut(sphere(30)).clean(),'outer-dish')
    floors=[f for f in a.Faces() if f.BoundingBox().zmax < -1.999]
    assert len(floors)==1
    a=check(a.shell(floors,-2,kind='arc'),'native 2 mm shell')
    roof=[f for f in a.Faces() if f.geomType()=='SPHERE' and f.BoundingBox().zmax<4]
    assert len(roof)==1
    rim=[e for e in roof[0].Edges() if any(not f.isSame(roof[0]) and any(e.isSame(ee) for ee in f.Edges()) for f in a.Faces())]
    print('inner roof edges',len(rim),flush=True)
    if p.roof_blend: a=check(a.fillet(p.roof_blend,rim).clean(),'roof fillet')
    rim=[e for e in a.Edges() if e.BoundingBox().zmin>5 and e.BoundingBox().zmax<6.99]
    assert len(rim)>0
    a=check(a.fillet(1,rim).clean(),'top blend')
    a=check(a.fillet(p.bottom_blend,[e for e in a.Edges() if e.BoundingBox().zmax < -1.999]),'bottom blend')
    boss=cq.Solid.makeCylinder(p.boss_radius,5.2,(0,0,-1.5))
    boss=boss.fillet(.2,[e for e in boss.Edges() if e.BoundingBox().zmax < -1.499])
    a=check(a.fuse(boss).clean(),'stem boss')
    w=p.stem_width/2; h=p.stem_length/2
    pts=[(-w,-h),(w,-h),(w,-w),(h,-w),(h,w),(w,w),(w,h),(-w,h),(-w,w),(-h,w),(-h,-w),(-w,-w)]
    cross=cq.Workplane('XY',origin=(0,0,-1.6)).polyline(pts).close().extrude(5.3).val()
    cross=cross.fillet(.3,[e for e in cross.Edges() if e.BoundingBox().zlen>5])
    a=check(a.cut(cross.cut(sphere(32))).clean(),'MX cross')
    es=[e for e in a.Edges() if e.geomType()=='CIRCLE' and abs(e.BoundingBox().zmin-2.9141)<.001 and abs(e.Length()-2*math.pi*p.boss_radius)<.001]
    assert len(es)==1
    a=check(a.fillet(1,es).clean(),'boss root blend')
    es=[e for e in a.Edges() if abs(e.BoundingBox().zmin+1.5)<1e-5 and abs(e.BoundingBox().zmax+1.5)<1e-5 and max(abs(e.BoundingBox().xmin),abs(e.BoundingBox().xmax),abs(e.BoundingBox().ymin),abs(e.BoundingBox().ymax))<2.3]
    assert len(es)==24
    a=check(a.fillet(.2,es).clean(),'socket entry blend')
    return a
if __name__=='__main__':
    out=Path(sys.argv[1]); p=Params(roof_blend=float(sys.argv[2]) if len(sys.argv)>2 else 1.,bottom_blend=float(sys.argv[3]) if len(sys.argv)>3 else .9,stem_width=float(sys.argv[4]) if len(sys.argv)>4 else 1.42)
    start=time.monotonic();a=cap(p);cq.exporters.export(a,str(out));print('exported',out,'seconds',time.monotonic()-start,flush=True);a.exportStl(str(out.with_suffix('.stl')),.015,.1,relative=False)
