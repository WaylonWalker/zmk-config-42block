"""Integrated native center proof, generated outer + native seam + native local cutters.
Original references never accessed here. Includes benchmark original plate/insert;
future universal M4 hardware redesign not applied.
"""
from pathlib import Path
import argparse,json
import cadquery as cq
from case_outer import build as build_outer
from seam_native import tool as seam_tool,Seam
from center_tools import *
from battery import Battery,battery_cutter,positioned
from latch import battery_with_latch
from mesh_audit import mesh_audit
def stock():
 s,_=build_outer()
 t=seam_tool(Seam(gap=.1))
 parts=sorted(s.cut(t,t.mirror('YZ')).clean().Solids(),key=lambda x:x.Center().x)
 assert len(parts)==3
 return valid(parts[1],'native center partition')
def build(p=Battery(),out=Path('out'),stock_step=None):
 if stock_step:
    # Only a known source-generated native intermediate (not reference).
    s=valid(cq.importers.importStep(str(stock_step)).val(),'generated seam stock checkpoint')
 else:s=stock()
 out.mkdir(parents=True,exist_ok=True)
 stockbody=s
 cq.exporters.export(s,str(out/'native-center-stock.step'))
 tools={'battery-with-native-latch':positioned(battery_with_latch(p),p),'reset-unblended':reset_tool(blend=False),'original-front-insert-benchmark':insert_tool()}
 report=dict(stage='center hardware partial native integration; NOT whole final center',battery=asdict(p),stock_source='native case_outer.py and seam_native.py or known native STEP checkpoint',stock_volume_mm3=s.Volume(),cuts=[],overlaps={})
 for label,t in tools.items():
   v=s.Volume();s=valid(s.cut(t).clean(),label);removed=v-s.Volume();assert removed>0
   report['cuts'].append(dict(feature=label,removed_mm3=removed,remaining_mm3=s.Volume(),valid=s.isValid(),solids=1))
   print(report['cuts'][-1],flush=True)
   cq.exporters.export(t,str(out/(label+'.step')))
 for a,t in tools.items():
   for b,k in tools.items():
    if a<b:report['overlaps'][a+' / '+b]=t.intersect(k).Volume()
 # Protect M4 local reserve zones agreed with joint agent; envelope screen.
 def reserve(x,y):
    return cq.Solid.makeBox(27,12.8,18,V(x-13.5,y-6.4,0))
 report['joint_reserve_intersections']={}
 for x,y in [(56.90355,-41),(-56.90355,-41),(108.58783,70.6),(-108.58783,70.6),(81,70),(-81,70)]:
    g=reserve(x,y);report['joint_reserve_intersections'][f'{x},{y}']={k:t.intersect(g).Volume() for k,t in tools.items()}
 step=out/'center-stage.step';stl=out/'center-stage-RAW-NOT-PRINT.stl';cq.exporters.export(s,str(step))
 for tol,ang in [(.025,.1),(.03,.15),(.015,.08),(.05,.2)]:
   cq.exporters.export(s,str(stl),tolerance=tol,angularTolerance=ang)
   m=mesh_audit(stl);print('mesh',m,flush=True)
   if m['topology_pass']:break
 r=cq.importers.importStep(str(step)).val()
 assert r.isValid() and len(r.Solids())==1
 report.update(volume_mm3=s.Volume(),mesh=m,step_roundtrip_delta_mm3=r.Volume()-s.Volume(),remaining_features='battery small latch/side junction discrepancy, reset R6 blend, controller/power pockets, return corridors, doors, universal M4 design and full integration')
 (out/'center-stage-audit.json').write_text(json.dumps(report,indent=2))
 if m['topology_pass']:
    stl.rename(out/'center-stage-PRINT.stl')
 else:print('RAW MESH GATE FAILED; review STEP only',flush=True)
 print('DONE',out,flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,default=Path('out'));ap.add_argument('--native-stock',type=Path);ap.add_argument('--battery-width',type=float,default=32);args=ap.parse_args()
 build(replace(Battery(),width=args.battery_width),args.out,args.native_stock)
