"""Native source battery cavity regeneration excluding ORIGINAL rear insert,
with actual deliberate M4×8 door tool. Original source exact transverse roof
and latch representation retained; new rear threaded station separate design.
No original reference geometry as CAD operand.
"""
import sys,json,cadquery as cq
from pathlib import Path
V=cq.Vector
R=Path('../center-roof-orientation').resolve();B=Path('../center-battery').resolve();sys.path.insert(0,str(B));sys.path.insert(0,str(R))
from battery import Battery,positioned,rim,valid
from roof_native import cavity_transverse
from latch_transverse import build as latch_transverse
from door_m4 import Hardware,new_rear_tool,door,screw
O=Path('out');O.mkdir(exist_ok=True)
def mk():
 p=Battery();h=Hardware()
 a=cavity_transverse(p);a=valid(a.fuse(rim(p),latch_transverse(width=p.width-2,length=p.length)).clean(),'true native original cavity/seat/latch excluding old insert');print('base no original rear insert',a.Volume(),flush=True)
 n=new_rear_tool(p,h);t=valid(a.fuse(n).clean(),'true new M4 native battery tool');print('new cavity with M4',t.Volume(),flush=True)
 old=cq.importers.importStep(str(R/'out/battery-transverse.step')).val();x=old.cut(t);y=t.cut(old);assert x.isValid() and y.isValid();print('old-only cavity (restore actual source material)',x.Volume(),'new-only (remove)',y.Volume(),flush=True)
 for name,s in [('battery-without-original-insert-local',a),('battery-m4-new-tool-local',t),('battery-m4-new-tool-world',positioned(t,p)),('battery-old-tool-world',positioned(old,p)),('door-m4-world',positioned(door(p,h),p)),('door-m4-screw-world',positioned(screw(p,h),p))]:
  cq.exporters.export(s,str(O/(name+'.step')));cq.exporters.export(s,str(O/(name+'.stl')),tolerance=.025,angularTolerance=.1)
 rep=dict(status='native source original battery base reconstructed excluding old insert; new actual same M4×8 design source-local, no center integration yet',old_only_cavity_mm3=x.Volume(),new_only_cavity_mm3=y.Volume(),new_native_cavity_mm3=t.Volume(),old_native_cavity_mm3=old.Volume(),world_datum=[0,25,1],rotation_z=-90,limitations=['new M4 short insert nominal supplier envelope not measured','new battery door retention and physical print not certified'])
 (O/'battery-m4-tool-audit.json').write_text(json.dumps(rep,indent=2))
if __name__=='__main__':mk()
