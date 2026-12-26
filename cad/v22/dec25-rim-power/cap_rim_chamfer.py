"""Native original Chamfer29 (1mm equal-offset) on inner cap well top rim.
Source analytic rounded profile expanded by native normal offset, ruled 45-deg
loft from z=22 to z=23. Actual supplied operands are team-generated CAD only.
No lower features, external chamfer, wire path or mesh is reconstructed.
"""
import cadquery as cq,json,argparse
from dataclasses import dataclass,asdict
from pathlib import Path
import sys
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'lower-v9a'))
from serial_ops import cut,intersect
from cap_well_round import profile,Well
@dataclass(frozen=True)
class Rim:
    top_z:float=23
    chamfer_mm:float=1.
def build(p=Rim(),well=Well()):
    f,_=profile(well);w=f.outerWire()
    ws=w.offset2D(p.chamfer_mm,'arc');assert len(ws)==1
    u=ws[0];area1=f.Area();area2=cq.Face.makeFromWires(u).Area()
    assert len(w.Edges())==len(u.Edges()) and area2>area1
    t=cq.Solid.makeLoft([w.translate((0,0,p.top_z-p.chamfer_mm)),u.translate((0,0,p.top_z))],ruled=True)
    assert t.isValid() and len(t.Solids())==1
    return t,dict(params=asdict(p),profile_edge_count=len(w.Edges()),base_area_mm2=area1,top_area_mm2=area2,tool_volume_mm3=t.Volume(),source='FeatureScript Chamfer29 width1 equal offset FACE_OFFSET, 45° tangent propagation, native analytic profile normal offset loft recreation')
def load(path):
 s=cq.importers.importStep(str(path)).solids().vals();assert len(s)==1 and s[0].isValid();return s[0]
def main(side,src=None):
 out=R/'rim-chamfer-proof';out.mkdir(exist_ok=True)
 before=load(Path(src) if src else R/'lower-v9a-proof'/f'{side}-lower-21.step')
 tool,meta=build()
 if side=='left':tool=tool.mirror('YZ')
 after=cut(before,tool)
 assert after.isValid() and len(after.Solids())==1
 # Symmetric independent check below chamfer start (guard avoids coincident cut plane)
 guard=cq.Solid.makeBox(400,250,22.9,cq.Vector(-200,-125,-1)) # top z21.9
 old=intersect(before,guard);new=intersect(after,guard)
 add,rem=cut(new,old).Volume(),cut(old,new).Volume()
 print(side,'guard',add,rem,flush=True);assert max(add,rem)<1e-5
 p=out/f'{side}-rim-chamfer-v1.step';cq.exporters.export(after,str(p));after.exportStl(str(out/f'{side}-rim-chamfer-v1.stl'),.025,.1)
 ss=load(p)
 report=dict(side=side,valid=ss.isValid(),solids=len(ss.Solids()),before_volume_mm3=before.Volume(),after_volume_mm3=after.Volume(),removed_mm3=before.Volume()-after.Volume(),lower_guard_top_z_mm=21.9,lower_guard_added_mm3=add,lower_guard_removed_mm3=rem,chamfer=meta)
 (out/f'{side}-chamfer-proof.json').write_text(json.dumps(report,indent=2));print(report,flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('side',choices=['left','right']);a.add_argument('--source-step');p=a.parse_args();main(p.side,p.source_step)
