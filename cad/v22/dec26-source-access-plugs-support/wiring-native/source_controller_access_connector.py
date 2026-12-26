"""Original authored connector between Sketch73 access and Sketch68.
Sketch74 on .2 offset Sketch73 front face y−44.8, local X117.59398405..127
and Z2..10. Extrude47 REMOVE6 toward +Y; source Chamfer10 2mm selected
four swept longitudinal edges. Native cavity tool equivalent chamfer on
four long edges (source case junction later R1/R2 operations not certified).
No original CAD operand.
"""
from dataclasses import dataclass
import json,cadquery as cq
from row_route_native import R,V,load,fastover,layout,marker
@dataclass(frozen=True)
class Connector:
 source_x_min:float=117.59398405
 source_x_max:float=127.
 original_sketch73_front_y:float=-45.
 source_boolean_offset:float=.2
 source_zmin:float=2.
 source_zmax:float=10.
 source_length:float=6.
 source_chamfer:float=2.
 @property
 def y(self):return self.original_sketch73_front_y+self.source_boolean_offset
def tool(p=Connector()):
 b=cq.Solid.makeBox(p.source_x_max-p.source_x_min,p.source_length,p.source_zmax-p.source_zmin,V(p.source_x_min,p.y,p.source_zmin));es=[e for e in b.Edges() if e.BoundingBox().ylen>p.source_length-.001];assert len(es)==4
 q=b.chamfer(p.source_chamfer,None,es);assert q.isValid() and len(q.Solids())==1;return q
if __name__=='__main__':
 out=R/'out';p=Connector();q=tool(p);a=load(out/'sketch73-final-access-source-tool.step');b=load(out/'sketch68-final-access-source-tool.step');g=load(out/'source-front-transverse-groove-tool.step');r=dict(source='Sketch74/Extrude47 actual native four-edge chamfered cavity equivalent source Chamfer10, later junction R1/R2 source pending',native_valid=q.isValid(),solids=len(q.Solids()),volume_mm3=q.Volume(),source73_overlap_mm3=fastover(q,a),source68_overlap_mm3=fastover(q,b),source_broad_overlap_mm3=fastover(q,g),marker_overlap=[fastover(q,marker(k,'right')) for k in layout()]);print(r,flush=True);cq.exporters.export(q,str(out/'sketch74-controller-access-connector-tool.step'));q.exportStl(str(out/'sketch74-controller-access-connector-tool.stl'),.025,.1);(out/'sketch74-controller-access-connector-proof.json').write_text(json.dumps(r,indent=2))
