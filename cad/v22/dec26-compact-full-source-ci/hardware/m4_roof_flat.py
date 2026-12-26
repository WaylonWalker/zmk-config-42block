"""Approved native NEW M4 screw pilot roof, terminal Ø.1mm flat.
Input is the previous source-generated transverse battery base without original
insert, and prior exact source-generated M4 cone tool for signed comparison.
No original STEP or mesh as operative input. This deliberately edits only a
retrievable new M4 feature, not original battery/negative geometry.
"""
from dataclasses import dataclass,asdict
from pathlib import Path
import argparse,json,math,cadquery as cq
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut,BRepAlgoAPI_Fuse
V=cq.Vector
@dataclass(frozen=True)
class Roof:
    local_screw_y:float=32.5
    world_datum_y:float=25.
    world_datum_z:float=1.
    boss_radius:float=5.25
    boss_clearance:float=.25
    boss_top:float=3.5
    pilot_radius:float=2.8
    insert_start:float=6.45
    insert_length:float=4.
    pilot_depth:float=4.5
    screw_seat:float=2.45
    screw_length:float=8.
    terminal_radius:float=.05

def valid(s):assert s.isValid() and len(s.Solids())==1;return s
def load(p):return valid(cq.importers.importStep(str(p)).solids().val())
def rear_tool(p=Roof()):
    recess=p.boss_radius+p.boss_clearance;roof=p.boss_top+.3;end=p.insert_start+p.pilot_depth;top=end+p.pilot_radius-p.terminal_radius
    xy=[(0,-4),(recess,-4),(recess,roof),(p.pilot_radius,roof+recess-p.pilot_radius),(p.pilot_radius,end),(p.terminal_radius,top),(0,top)]
    return valid(cq.Workplane('XZ').polyline(xy).close().revolve(360,(0,0),(0,1)).val()).translate((0,p.local_screw_y,0))
def build(base,p=Roof()):return valid(base._bool_op((base,),(rear_tool(p),),BRepAlgoAPI_Fuse(),parallel=False))
def world(s,p=Roof()):return s.rotate((0,0,0),(0,0,1),-90).translate((0,p.world_datum_y,p.world_datum_z))
def main(base,old,out):
    p=Roof();n=build(load(base),p);a=load(old);missing=a._bool_op((a,),(n,),BRepAlgoAPI_Cut(),parallel=False);extra=n._bool_op((n,),(a,),BRepAlgoAPI_Cut(),parallel=False);expected=math.pi*p.terminal_radius**3/3;assert missing.isValid() and extra.isValid() and abs(missing.Volume()-expected)<.0001 and extra.Volume()<1e-6
    out=Path(out);out.mkdir(parents=True,exist_ok=True);cq.exporters.export(n,str(out/'battery-m4-roof-flat-local.step'));cq.exporters.export(world(n,p),str(out/'battery-m4-roof-flat-world.step'));r=dict(params=asdict(p),old_minus_new_mm3=missing.Volume(),new_minus_old_mm3=extra.Volume(),analytic_expected_loss_mm3=expected);(out/'approved-roof-delta.json').write_text(json.dumps(r,indent=2));print(r)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('base_native_local_step');p.add_argument('prior_native_cone_local_step');p.add_argument('output_dir');a=p.parse_args();main(a.base_native_local_step,a.prior_native_cone_local_step,a.output_dir)
