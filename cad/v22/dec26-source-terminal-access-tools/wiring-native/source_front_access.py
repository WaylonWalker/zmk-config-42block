"""Native source underside-access windows: original Sketch57/66/67/68,
Extrude35–38, actual true native R3 Fillet22 (each 4 vertical edges) and 2mm
Chamfer7 upper caps. Original source Boolean24 subtract. Fifth Sketch73/
Extrude46 is UP_TO_SURFACE controller cap and intentionally separate until
actual end datum recovered. No reference original solid operands.
"""
from dataclasses import dataclass
import math,json,cadquery as cq
from row_route_native import R,V,layout,marker,fastover,load
@dataclass(frozen=True)
class Access:
 name:str; anchor:tuple; long:float;width:float;yaw:float;depth:float;side:str;clipped_outer_x:float|None=None;fillet:float=3.;chamfer:float=2.
def controls():
 return (
 Access('sketch57',(-60.,-28.),50.,10.,173.,8.,'left'),
 Access('sketch66',(-130.,-16.),46.,10.,164.,8.,'left'),
 Access('sketch67',(45.,-30.),48.,10.,-8.,8.,'right'),
 Access('sketch68',(178.,-24.),65.,12.,-174.,10.,'right',178.))
def points(p):
 a=math.radians(p.yaw);d=V(math.cos(a),math.sin(a),0);n=V(-d.y,d.x,0) if p.side=='left' or p.clipped_outer_x is not None else V(d.y,-d.x,0);s=V(*p.anchor,0);u=s+d.multiply(p.long);v=u+n.multiply(p.width);w=s+n.multiply(p.width)
 if p.clipped_outer_x is not None:w=v+d.multiply((p.clipped_outer_x-v.x)/d.x)
 return [s,u,v,w]
def tool(p):
 q=points(p);w=cq.Wire.assembleEdges([cq.Edge.makeLine(a,b) for a,b in zip(q,q[1:]+q[:1])]);b=cq.Solid.extrudeLinear(w,[],V(0,0,p.depth));assert b.isValid();es=[e for e in b.Edges() if e.BoundingBox().zlen>p.depth-.001];assert len(es)==4
 f=b.fillet(p.fillet,es);assert f.isValid() and len(f.Solids())==1
 top=[e for e in f.Edges() if abs(e.BoundingBox().zmin-p.depth)<1e-6 and abs(e.BoundingBox().zmax-p.depth)<1e-6];assert len(top)==8
 c=f.chamfer(p.chamfer,None,top);assert c.isValid() and len(c.Solids())==1;return c
if __name__=='__main__':
 out=R/'out';front=load(out/'source-front-transverse-groove-tool.step');bus=load(out/'source-right-outboard-bus-combined-tool.step');rows=[]
 for p in controls():
  t=tool(p);g=[]
  for i,k in enumerate(layout()):
   g.append(dict(key=i+1,marker_mm3=fastover(t,marker(k,p.side))))
  q=dict(name=p.name,side=p.side,points=[x.toTuple() for x in points(p)],depth=p.depth,fillet=p.fillet,chamfer=p.chamfer,valid=t.isValid(),solids=len(t.Solids()),volume_mm3=t.Volume(),front_positive_overlap_mm3=fastover(t,front),outboard_bus_positive_overlap_mm3=fastover(t,bus),markers=g);print(q,flush=True);cq.exporters.export(t,str(out/f'{p.name}-front-access-source-tool.step'));t.exportStl(str(out/f'{p.name}-front-access-source-tool.stl'),.025,.1);rows.append(q);(out/'source-front-access-tool-proof.json').write_text(json.dumps(rows,indent=2))
