"""Native saddle cap with exact source R6 dish lip constructed on wide stock.
No reference geometry imported. Original proprietary loft interpolation approximated.
"""
from saddle_native_v22 import *
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
def common(a,b):return a._bool_op((a,),(b,),BRepAlgoAPI_Common(),parallel=False)
def wide_rim_stock(p):
    # Sacrificial construction object allows OCCT to compute the source's
    # actual R6 tangent chain without narrow-shell edge overflow problems.
    # Later restricted to the cap's own native outer loaf and hollow shell.
    stock=cq.Solid.makeBox(40,40,25,V(-20,-20,p.tip_z-25))
    stock=check(cut(stock,sphere(p)).clean(),'R6 stock spherical dish')
    stock=check(cut(stock,sweep_tool(p)).clean(),'R6 stock toroidal half')
    edges=[]
    for e in stock.Edges():
        bb=e.BoundingBox()
        fs=[f.geomType() for f in stock.Faces() if any(e.isSame(ee) for ee in f.Edges())]
        if abs(bb.zmin-p.tip_z)<1e-5 and abs(bb.zmax-p.tip_z)<1e-5 and 'SPHERE' in fs and 'PLANE' in fs:
            edges.append(e)
    assert len(edges)==1
    return check(stock.fillet(p.outer_rim_radius,edges).clean(),'exact R6 native wide-stock lip')
def rim_stage(p=Saddle(),periodic=False):
    a=check(outer_loft(p,periodic),'native source loft')
    a=check(cut(a,sphere(p)).clean(),'native sphere dish')
    floors=[f for f in a.Faces() if f.BoundingBox().zmax<p.bottom_z+1e-5];assert len(floors)==1
    a=check(a.shell(floors,-p.shell_thickness,kind='arc'),'true 2mm shell')
    a=check(cut(a,sweep_tool(p)).clean(),'native toroidal half')
    a=check(common(a,wide_rim_stock(p)).clean(),'native cap restricted to R6 lip')
    return a
def rim_edges(a):
    out=[]
    # Identify true outer side faces by physical extent: lower z=-2,
    # radial extent reaching 9mm. Inner shell side extends to 7mm.
    outer=[f for f in a.Faces() if f.geomType()=='BSPLINE' and f.BoundingBox().zmin<-1.99 and max(abs(f.BoundingBox().xmin),abs(f.BoundingBox().xmax),abs(f.BoundingBox().ymin),abs(f.BoundingBox().ymax))>8.]
    assert len(outer)>0
    for e in a.Edges():
        b=e.BoundingBox()
        if b.zmin>3.8 and any(any(e.isSame(ee) for ee in f.Edges()) for f in outer):
            out.append(e)
    print('outer rim edge count',len(out),flush=True)
    return out
def cap(p=Saddle(),periodic=False,outer_round=1.0):
    a=rim_stage(p,periodic)
    inspect_edges(a)
    if outer_round:
        es=rim_edges(a)
        a=check(a.fillet(outer_round,es).clean(),'source R1 outer rim overflow')
    return finish_stem(a,p)
if __name__=='__main__':
    a=cap(Saddle(),len(sys.argv)>3 and sys.argv[3]=='periodic',float(sys.argv[2]) if len(sys.argv)>2 else 1.)
    cq.exporters.export(a,sys.argv[1]);a.exportStl(sys.argv[1].replace('.step','.stl'),.015,.1,relative=False)
