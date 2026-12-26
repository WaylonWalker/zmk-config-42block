"""Native source stepped positive access tools and retained separate plugs.
Source Fillet22/Chamfer7 basic bodies, 2mm inset neck, z3 shoulder and both
1mm shoulder chamfers, outward .5 lip and true .5 upper cap chamfer;
Boolean24 source .2 offset all faces uses native OCCT offset candidate;
source Extrude75 separately clips retained positives above z2.
Source actual Sketch67 separately recovered by center track; no reference
operands. Full production case cut not implied by tool proof.
"""
from dataclasses import dataclass
from source_front_access import *
from row_route_native import fuse,intersect,cut
from OCP.BRepOffsetAPI import BRepOffsetAPI_MakeOffsetShape
from OCP.BRepOffset import BRepOffset_Skin
from OCP.GeomAbs import GeomAbs_Intersection
@dataclass(frozen=True)
class Steps:
 neck_inset:float=2.
 shoulder_z:float=3.
 shoulder_chamfer:float=1.
 lip_outset:float=.5
 lip_height:float=1.
 lip_chamfer:float=.5
 retained_plug_top:float=2.
 boolean_offset:float=.2
def horizontal_face(s,z):
 q=[f for f in s.Faces() if abs(f.BoundingBox().zmin-z)<1e-6 and abs(f.BoundingBox().zmax-z)<1e-6];assert len(q)==1,(z,len(q));return q[0]
def inset(w,d):
 a=[x for x in w.offset2D(-d,kind='arc') if x.isValid()];assert len(a)==1;a=a[0];assert cq.Face.makeFromWires(a).Area()<cq.Face.makeFromWires(w).Area();return a
def above(s,z):
 bb=s.BoundingBox();return intersect(s,cq.Solid.makeBox(bb.xlen+2,bb.ylen+2,bb.zmax-z+1,V(bb.xmin-1,bb.ymin-1,z)))
def below(s,z):
 bb=s.BoundingBox();return intersect(s,cq.Solid.makeBox(bb.xlen+2,bb.ylen+2,z-bb.zmin+1,V(bb.xmin-1,bb.ymin-1,bb.zmin-1)))
def build(p,st=Steps()):
 base=tool(p);w=horizontal_face(base,0).outerWire();n=inset(w,st.neck_inset);l=inset(w,st.neck_inset-st.lip_outset)
 neck=cq.Solid.extrudeLinear(n,[],V(0,0,st.shoulder_z));wide=above(base,st.shoulder_z);s=fuse(neck,wide);assert s.isValid() and len(s.Solids())==1
 es=[e for e in s.Edges() if abs(e.BoundingBox().zmin-st.shoulder_z)<1e-6 and abs(e.BoundingBox().zmax-st.shoulder_z)<1e-6];assert len(es)==16,len(es)
 try:c=s.chamfer(st.shoulder_chamfer,None,es);assert c.isValid() and len(c.Solids())==1;meta=dict(shoulder='genuine BRep 1mm chamfer both inner/outer z3 loops',edge_count=16)
 except Exception as ex:
  # Native analytic equal-offset 45° source section alternative, not mesh repair.
  # Same as two 1mm shoulder chamfers over 2mm neck offset where they meet.
  a=st.shoulder_z-st.shoulder_chamfer;b=st.shoulder_z+st.shoulder_chamfer
  q=cq.Solid.extrudeLinear(n,[],V(0,0,a));r=cq.Solid.makeLoft([n.translate((0,0,a)),w.translate((0,0,b))],True);c=fuse(q,r,above(base,b));assert c.isValid() and len(c.Solids())==1;meta=dict(shoulder='native analytic source-section 45degree ruled loft, true double edge chamfer OCC failure',exception=repr(ex))
 lip=cq.Solid.extrudeLinear(l,[],V(0,0,st.lip_height));t=[e for e in lip.Edges() if abs(e.BoundingBox().zmin-st.lip_height)<1e-6 and abs(e.BoundingBox().zmax-st.lip_height)<1e-6];assert len(t)==8
 lip=lip.chamfer(st.lip_chamfer,None,t);assert lip.isValid()
 final=fuse(c,lip);assert final.isValid() and len(final.Solids())==1;plug=below(final,st.retained_plug_top);assert plug.isValid() and len(plug.Solids())==1;return final,plug,meta
def offset(s,st=Steps()):
 op=BRepOffsetAPI_MakeOffsetShape();op.PerformByJoin(s.wrapped,st.boolean_offset,1e-6,BRepOffset_Skin,False,False,GeomAbs_Intersection,True);assert op.IsDone();q=cq.Shape.cast(op.Shape());assert q.isValid() and len(q.Solids())==1;return q
if __name__=='__main__':
 out=R/'out';allp=[q for q in controls() if q.name!='sketch67']+[Access('sketch73',(127.,-45.),30.,12.,-90.,14.,'right')];rows=[]
 for p in allp:
  print('source',p.name,flush=True);s,g,m=build(p);r=dict(name=p.name,side=p.side,metadata=m,valid=s.isValid(),solid_count=len(s.Solids()),volume_mm3=s.Volume(),plug_valid=g.isValid(),plug_volume_mm3=g.Volume());cq.exporters.export(s,str(out/(p.name+'-stepped-positive-source-tool.step')));cq.exporters.export(g,str(out/(p.name+'-retained-source-plug.step')));g.exportStl(str(out/(p.name+'-retained-source-plug.stl')),.025,.1);print(r,flush=True)
  try:
   q=offset(s);r.update(offset_valid=True,offset_native_volume_mm3=q.Volume());cq.exporters.export(q,str(out/(p.name+'-boolean24-offset-source-tool.step')));q.exportStl(str(out/(p.name+'-boolean24-offset-source-tool.stl')),.025,.1)
  except Exception as ex:r.update(offset_valid=False,offset_failure=repr(ex))
  rows.append(r);print(r,flush=True);(out/'source-access-stepped-tool-proof.json').write_text(json.dumps(rows,indent=2))
