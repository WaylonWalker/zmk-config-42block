"""Generate actual compact center native hardware tools from committed source modules.
Fresh generated native STEP roundtrips preserve the reviewed feature parameterization;
no reference STEP or previous generated checkpoint is an operative input.
"""
from pathlib import Path
import argparse,json,math,cadquery as cq
from battery import Battery,rim,positioned,valid
from roof_native import cavity_transverse
from latch_transverse import build as latch_transverse
from door_m4 import Hardware,new_rear_tool
from center_tools import reset_tool,insert_tool
from m4_roof_flat import Roof,build as flat_builder,world
from power import power,positioned as power_positioned
from measured_eemb import build as measured,position as measured_position

def native(s,label):return valid(s,label)
def output(s,path):
 native(s,path.name);cq.exporters.export(s,str(path));return native(cq.importers.importStep(str(path)).solids().val(),path.name+' reload')
def main(out):
 out=Path(out).resolve();out.mkdir(parents=True,exist_ok=True)
 p=Battery();h=Hardware();roof=Roof()
 # Same authored source base geometry and feature chronology as native_battery_m4_tool.py.
 base=native(cavity_transverse(p).fuse(rim(p),latch_transverse(width=p.width-2,length=p.length)).clean(),'source native cavity/latch excluding original rear insert')
 sharp=native(base.fuse(new_rear_tool(p,h)).clean(),'new exact sharp M4 pilot benchmark')
 base=output(base,out/'battery-without-original-insert-local.step');sharp=output(sharp,out/'battery-m4-exact-cone-local.step')
 flat=flat_builder(base,roof);missing=sharp.cut(flat);extra=flat.cut(sharp);expected=math.pi*roof.terminal_radius**3/3
 assert missing.isValid() and extra.isValid() and abs(missing.Volume()-expected)<.0001 and extra.Volume()<1e-6
 delta=dict(old_minus_new_mm3=missing.Volume(),new_minus_old_mm3=extra.Volume(),expected_mm3=expected,terminal_diameter_mm=.1)
 battery=output(world(flat,roof),out/'battery-m4-roof-flat-world.step');print('native battery flat verified',delta,flush=True)
 tools={}
 tools['battery']=battery
 tools['reset']=output(reset_tool(blend=False),out/'reset-unblended.step')
 tools['front_insert']=output(insert_tool(),out/'original-front-insert-benchmark.step')
 ps,pr=power(rounds=True);ps=output(ps,out/'power-v2-native-local.step');tools['power']=output(power_positioned(ps),out/'power-tool-positioned.step')
 tools['measured_pack_noncompression']=output(measured_position(measured()['clearance']),out/'measured-pack-clearance-world.step')
 r=dict(source_only=True,flat_delta=delta,power_native_features=pr,tools={n:dict(volume_mm3=s.Volume(),valid=s.isValid(),solids=len(s.Solids())) for n,s in tools.items()})
 (out/'hardware-proof.json').write_text(json.dumps(r,indent=2));print('hardware complete',r,flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--output',type=Path,required=True);x=a.parse_args();main(x.output)
