"""Saddle cap first native source-dimension candidate. No original import."""
from saddle_v22_trial import *
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut,BRepAlgoAPI_Fuse
def cut(a,*b):return a._bool_op((a,),b,BRepAlgoAPI_Cut(),parallel=False)
def fuse(a,*b):return a._bool_op((a,),b,BRepAlgoAPI_Fuse(),parallel=False)
def finish_stem(a,p):
    # Original source Sketch1 Ø5.4, 4.1 cross length, variant1.17 width.
    # Original stem starts z=-1.5, boss extends to native roof. Entry .2,
    # vertical cross round .3 and boss-root R1. Cut cross only through
    # retained cavity spherical underside, not outer cap.
    ztop=p.dish_depth_z-p.shell_thickness+1.0
    boss=cq.Solid.makeCylinder(p.boss_radius,ztop-p.boss_bottom,V(0,0,p.boss_bottom))
    bottom=[e for e in boss.Edges() if abs(e.BoundingBox().zmax-p.boss_bottom)<1e-6]
    boss=check(boss.fillet(p.boss_entry,bottom),'boss entry-round')
    a=check(fuse(a,boss).clean(),'native stem boss')
    w=p.stem_width/2;h=p.stem_length/2
    pts=[(-w,-h),(w,-h),(w,-w),(h,-w),(h,w),(w,w),(w,h),(-w,h),(-w,w),(-h,w),(-h,-w),(-w,-w)]
    cross=cq.Workplane('XY',origin=(0,0,p.boss_bottom-.1)).polyline(pts).close().extrude(ztop-p.boss_bottom+.1).val()
    es=[e for e in cross.Edges() if e.BoundingBox().zlen>ztop-p.boss_bottom]
    cross=check(cross.fillet(p.stem_corner,es),'native MX cross tool')
    cross=check(cut(cross,sphere(p,p.dish_radius+p.shell_thickness)).clean(),'cross trimmed at inner sphere')
    a=check(cut(a,cross).clean(),'MX stem cross')
    root_z=p.dish_depth_z+p.dish_radius-math.sqrt((p.dish_radius+p.shell_thickness)**2-p.boss_radius**2)
    root=[e for e in a.Edges() if e.geomType()=='CIRCLE' and abs(e.BoundingBox().zmin-root_z)<.001 and abs(e.Length()-2*math.pi*p.boss_radius)<.001]
    print('root edges',len(root),flush=True);assert len(root)==1
    a=check(a.fillet(p.boss_root,root).clean(),'true R1 stem-root fillet')
    entry=[e for e in a.Edges() if abs(e.BoundingBox().zmin-p.boss_bottom)<1e-6 and abs(e.BoundingBox().zmax-p.boss_bottom)<1e-6 and max(abs(e.BoundingBox().xmin),abs(e.BoundingBox().xmax),abs(e.BoundingBox().ymin),abs(e.BoundingBox().ymax))<p.stem_length/2+p.stem_entry+.06]
    print('entry edges',len(entry),flush=True);assert len(entry)==24
    a=check(a.fillet(p.stem_entry,entry).clean(),'true .2 cross entry fillet')
    return a
def cap(p=Saddle(),periodic=False,rim=None):
    a=check(outer_loft(p,periodic),'native outer loft')
    a=check(cut(a,sphere(p)).clean(),'native spherical dish')
    floors=[f for f in a.Faces() if f.BoundingBox().zmax<p.bottom_z+1e-5];assert len(floors)==1
    a=check(a.shell(floors,-p.shell_thickness,kind='arc'),'native shell')
    a=check(cut(a,sweep_tool(p)).clean(),'native toroidal half dish')
    if rim:
      es=[]
      for e in a.Edges():
        b=e.BoundingBox();fs=[f.geomType() for f in a.Faces() if any(e.isSame(ee) for ee in f.Edges())]
        if b.zmin>3.8 and b.zmax>4.8 and 'SPHERE' in fs and 'PLANE' in fs:es.append(e)
      assert len(es)==1
      a=check(a.fillet(rim,es).clean(),'native rim trial')
    return finish_stem(a,p)
if __name__=='__main__':
    a=cap(Saddle(),False,float(sys.argv[2]) if len(sys.argv)>2 else None)
    cq.exporters.export(a,sys.argv[1]);a.exportStl(sys.argv[1].replace('.step','.stl'),.015,.1,relative=False)
