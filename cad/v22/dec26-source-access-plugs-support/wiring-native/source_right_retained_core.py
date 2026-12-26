"""Original source Sketch90 / Extrude63 / Fillet34 / Chamfer11.
Source core from upper cap of actual source Sketch68 cavity (z10.2 with .2
offset), 1mm inset four straight source edges. Source startOffset .2 from
roof, up to Top z0: actual 10mm high positive. Native R2 verticals and equal
1mm chamfer both cap contours. Separate source later Extrude82 slot addition
connects core to another source body; not yet integrated actual case.
No original CAD operand.
"""
from dataclasses import dataclass
from math import sqrt
from source_front_access import *
@dataclass(frozen=True)
class Core:
 boolean_offset:float=.2
 cap_chamfer:float=2.
 authored_upper_cap_inset:float=1.
 source_start_offset:float=.2
 core_vertical_fillet:float=2.
 core_cap_chamfer:float=1.
 @property
 def actual_outer_inset(self):return self.cap_chamfer-self.boolean_offset*(sqrt(2)-1)+self.authored_upper_cap_inset
def tool(p=Core()):
 src=controls()[-1];v=points(src);w=cq.Wire.assembleEdges([cq.Edge.makeLine(a,b) for a,b in zip(v,v[1:]+v[:1])]);ww=w.offset2D(-p.actual_outer_inset,kind='intersection');assert len(ww)==1;w=ww[0];d=src.depth+p.boolean_offset-p.source_start_offset;b=cq.Solid.extrudeLinear(w,[],V(0,0,d));edges=[e for e in b.Edges() if e.BoundingBox().zlen>d-.001];assert len(edges)==4;f=b.fillet(p.core_vertical_fillet,edges);assert f.isValid();caps=[e for e in f.Edges() if (abs(e.BoundingBox().zmin)<1e-6 and abs(e.BoundingBox().zmax)<1e-6) or (abs(e.BoundingBox().zmin-d)<1e-6 and abs(e.BoundingBox().zmax-d)<1e-6)];assert len(caps)==16
 a=f.chamfer(p.core_cap_chamfer,None,caps);assert a.isValid() and len(a.Solids())==1;return a,w
if __name__=='__main__':
 p=Core();q,w=tool(p);out=R/'out';print('source core sharp profile verts',[(v.Center().x,v.Center().y) for v in w.Vertices()],flush=True);r=dict(source='Sketch90 1mm inward upper face offset, Extrude63 startOffset .2 UP_TO_SURFACE Top z0, Fillet34 R2, Chamfer11 1 both caps',native_valid=q.isValid(),solid_count=len(q.Solids()),volume_mm3=q.Volume(),source_outer_inset=p.actual_outer_inset,sharp_polygon=[v.Center().toTuple() for v in w.Vertices()],marker_overlaps=[fastover(q,marker(k,'right')) for k in layout()]);cq.exporters.export(q,str(out/'sketch90-right-retained-core-source-tool.step'));q.exportStl(str(out/'sketch90-right-retained-core-source-tool.stl'),.025,.1);(out/'sketch90-right-retained-core-source-proof.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
