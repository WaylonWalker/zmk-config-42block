"""Native transverse source-equivalent battery M4 successor for compact center.
Older v2 native BRep valid but raw pole topology failed; replace source native
surface parameterization, not mesh editing. Validate signed material unchanged.
"""
from family import *
from family_proof import valid,cut,common
from compact_screen import load
from pathlib import Path
import json
out=Path('shared-route/integrated-successor');out.mkdir(exist_ok=True)
old=load('center-battery/door-variant-v2/battery-new-m4-tool.step').rotate((0,0,0),(0,0,1),-90).translate((0,25,1));new=load('center-battery-m4-successor/out/battery-m4-new-tool-world.step');a,b=cut(old,new),cut(new,old);delta=dict(old_volume_mm3=old.Volume(),new_volume_mm3=new.Volume(),old_minus_new_mm3=a.Volume(),new_minus_old_mm3=b.Volume(),valid=a.isValid() and b.isValid());print(delta,flush=True);assert delta['valid'] and max(a.Volume(),b.Volume())<.001
s=cq.importers.importStep('proof-16.5/narrow36/center-stock.step').solids().val();t=cq.importers.importStep('shared-route/shared-center-route.step').solids().val();parts=[('battery_M4_transverse',new),('reset',load('center-battery/out-latch/reset-unblended.step')),('power',load('center-power/out/power-tool-positioned.step')),('front_insert_original_benchmark',load('center-battery/out-latch/original-front-insert-benchmark.step')),('shared_route',t)];rows=[]
for n,q in parts:
 before=s.Volume();s=cut(s,q);assert valid(s);r=dict(stage=n,removed_mm3=before-s.Volume(),valid=s.isValid(),solids=len(s.Solids()));rows.append(r);print(r,flush=True)
cq.exporters.export(s,str(out/'center-hardware-shared-route-successor.step'));s.exportStl(str(out/'center-hardware-shared-route-successor-RAW.stl'),.025,.1,relative=False);(out/'integration-report.json').write_text(json.dumps(dict(material_equivalence=delta,rows=rows,scope='actual native center hardware and deliberate shared route; full key crossover and joint integration separate'),indent=2))
