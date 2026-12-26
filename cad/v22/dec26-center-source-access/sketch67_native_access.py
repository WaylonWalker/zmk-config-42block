"""Sketch67 original modified native access shape: source Extrude37 48x10x8,
Fillet22 R3, Chamfer7 2 on cap; Extrude69 remove lower3; Sketch95 offset2,
Extrude70 to z0; Chamfer31 two step rim loops each 1; Sketch99 offset.5,
Extrude76 ADD1 and Chamfer35 .5; Boolean24 offsetAll .2 reFillet=false.
No original BRep used in construction. Keep true native chamfer and exact
parallel section fallback separately labeled.
"""
from dataclasses import dataclass,asdict
from pathlib import Path
import cadquery as cq,math,json
from OCP.BRepOffsetAPI import BRepOffsetAPI_MakeOffsetShape
from OCP.BRepOffset import BRepOffset_Skin
from OCP.GeomAbs import GeomAbs_Intersection
V=cq.Vector;O=Path('out')
@dataclass(frozen=True)
class Access67:
 length:float=48;width:float=10;depth:float=8;corner:float=3;top_chamfer:float=2;trim:float=3;neck_inset:float=2;transition:float=1;lip_expand:float=.5;lip_height:float=1;lip_chamfer:float=.5;boolean_offset:float=.2;final_entry_chamfer:float=.2;originx:float=45;originy:float=-30;yaw:float=-8
 def wire(self,r,z):
  # Every valid uniform offset profile has identical four tangent arc centers.
  w=self.width-2*self.corner+2*r;l=self.length-2*self.corner+2*r
  f=cq.Sketch().rect(l,w).vertices().fillet(r)._faces.Faces()[0]
  return f.outerWire().translate((self.length/2,-self.width/2,z))
 def world(self,q):return q.rotate((0,0,0),(0,0,1),self.yaw).translate((self.originx,self.originy,0))
def valid(q):assert q.isValid() and len(q.Solids())==1,(q.isValid(),len(q.Solids()));return q
def sect(p,stations):
 pieces=[]
 for (za,ra),(zb,rb) in zip(stations,stations[1:]):
  a,b=p.wire(ra,za),p.wire(rb,zb)
  q=cq.Solid.extrudeLinear(a,[],V(0,0,zb-za))if abs(ra-rb)<1e-9 else cq.Solid.makeLoft([a,b],ruled=True)
  pieces.append(valid(q))
 return valid(pieces[0].fuse(*pieces[1:]).clean())
def rings(q,z):return [e for e in q.Edges()if abs(e.BoundingBox().zmin-z)<1e-6 and abs(e.BoundingBox().zmax-z)<1e-6]
def true(p):
 q=cq.Solid.makeBox(p.length,p.width,p.depth,V(0,-p.width,0));q=valid(q.fillet(p.corner,[e for e in q.Edges()if e.BoundingBox().zlen>p.depth-.001]));q=valid(q.chamfer(p.top_chamfer,None,rings(q,p.depth)));q=valid(q.cut(cq.Solid.makeBox(60,20,p.trim,V(-5,-15,0))))
 n=p.corner-p.neck_inset;neck=cq.Solid.extrudeLinear(p.wire(n,0),[],V(0,0,p.trim));q=valid(q.fuse(neck).clean());es=rings(q,p.trim);assert len(es)==16,len(es);q=valid(q.chamfer(p.transition,None,es))
 lip=cq.Solid.extrudeLinear(p.wire(n+p.lip_expand,0),[],V(0,0,p.lip_height));q=valid(q.fuse(lip).clean());es=rings(q,p.lip_height);assert len(es)==8,len(es);q=valid(q.chamfer(p.lip_chamfer,None,es));return q
def section_nominal(p):
 r=p.corner;n=r-p.neck_inset;l=n+p.lip_expand
 return sect(p,[(0,l),(p.lip_height-p.lip_chamfer,l),(p.lip_height,n),(p.trim-p.transition,n),(p.trim+p.transition,r),(p.depth-p.top_chamfer,r),(p.depth,r-p.top_chamfer)])
def section_offset(p):
 r=p.corner;n=r-p.neck_inset;l=n+p.lip_expand;d=p.boolean_offset;k=d*(math.sqrt(2)-1)
 # Exact outward parallel of vertically extruded walls and 45 degree cone/plane faces,
 # trim at their sharp intersection (source reFillet false). No approximated mesh.
 return sect(p,[(-d,l+d),(p.lip_height-p.lip_chamfer+k,l+d),(p.lip_height+k,n+d),(p.trim-p.transition-k,n+d),(p.trim+p.transition-k,r+d),(p.depth-p.top_chamfer+k,r+d),(p.depth+d,r-p.top_chamfer+k)])
def final_case_source(p):
 # Source later Chamfer24 .2 selects actual outer case underside/offset
 # Extrude76 lip edge. Equivalent analytic widening only z=0.. .2.
 r=p.corner;n=r-p.neck_inset;l=n+p.lip_expand;d=p.boolean_offset;k=d*(math.sqrt(2)-1);c=p.final_entry_chamfer
 return sect(p,[(-d,l+d+c+d),(c,l+d),(p.lip_height-p.lip_chamfer+k,l+d),(p.lip_height+k,n+d),(p.trim-p.transition-k,n+d),(p.trim+p.transition-k,r+d),(p.depth-p.top_chamfer+k,r+d),(p.depth+d,r-p.top_chamfer+k)])
def offset(q,p):
 off=BRepOffsetAPI_MakeOffsetShape();off.PerformByJoin(q.wrapped,p.boolean_offset,1e-7,BRepOffset_Skin,False,False,GeomAbs_Intersection,True);assert off.IsDone();return valid(cq.Shape.cast(off.Shape()))
def main():
 p=Access67();rep={'source_params':asdict(p)}
 try:
  t=true(p);rep['native_true_chamfer']='PASS';print('true native chamfer',t.Volume(),flush=True)
 except Exception as ex:
  rep['native_true_chamfer']='BLOCKED '+repr(ex);t=section_nominal(p);print('native section fallback',t.Volume(),rep['native_true_chamfer'],flush=True)
 try:
  q=offset(t,p);rep['native_OCP_parallel_offset']='PASS';print('native outer parallel',q.Volume(),flush=True)
 except Exception as ex:
  rep['native_OCP_parallel_offset']='BLOCKED '+repr(ex);q=section_offset(p);print('analytic source equivalent native offset section fallback',q.Volume(),rep['native_OCP_parallel_offset'],flush=True)
 alt=section_offset(p);final=final_case_source(p);rep['final_source_Chamfer24']='native analytically equivalent .2mm exterior entry widening, source actual original owner compressed query explicitly targets Sketch99/Extrude76/Boolean24 offset body';rep['final_chamfered_cut_volume']=final.Volume();rep.update(nominal_volume=t.Volume(),actual_offset_volume=q.Volume(),analytic_section_offset_volume=alt.Volume(),both_valid=[t.isValid(),q.isValid(),alt.isValid()]);print(rep,flush=True)
 for n,s in [('sketch67-modified-native-positive-nominal',t),('sketch67-modified-native-offset-tool',q),('sketch67-modified-analytic-section-offset-tool',alt),('sketch67-final-source-case-tool',final),('sketch67-source-positive-plug',valid(t.intersect(cq.Solid.makeBox(60,20,2,V(-5,-15,0)))))]:cq.exporters.export(p.world(s),str(O/(n+'.step')))
 (O/'sketch67-native-tool-proof.json').write_text(json.dumps(rep,indent=2))
if __name__=='__main__':main()
