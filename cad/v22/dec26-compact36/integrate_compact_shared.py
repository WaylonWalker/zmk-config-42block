"""Apply deliberate compact shared route to actual native representative side/center hardware shell.
Not a full populated switch case; preserves native source lower cutter and actual hardware.
"""
from family import *
from family_proof import cut,common,valid,placed
from compact_screen import load,candidate,overlap
from pathlib import Path
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
out=Path('shared-route/integrated');out.mkdir(parents=True,exist_ok=True);root=Path('proof-16.5/narrow36');t=cq.importers.importStep('shared-route/shared-center-route.step').solids().val();g=cq.importers.importStep('shared-route/shared-center-route-guard.step').solids().val();assert valid(t)
rows=[]
for h in ['left','right']:
 s=cq.importers.importStep(str(root/(h+'-representative-rim.step'))).solids().val();before=s.Volume();a=cut(s,t);assert valid(a);r=dict(part=h,removed_mm3=before-a.Volume(),actual_valid=a.isValid(),solids=len(a.Solids()));rows.append(r);print(r,flush=True);cq.exporters.export(a,str(out/(h+'-shared-route.step')));a.exportStl(str(out/(h+'-shared-route-RAW.stl')),.035,.12,relative=False)
# Current actual native compact center stock; source center hardware exact.
# New source M4 battery tool deliberately replaces original battery lobe tool.
center=cq.importers.importStep(str(root/'center-stock.step')).solids().val();parts=[('battery_M4',load('center-battery/door-variant-v2/battery-new-m4-tool.step').rotate((0,0,0),(0,0,1),-90).translate((0,25,1))),('reset',load('center-battery/out-latch/reset-unblended.step')),('power',load('center-power/out/power-tool-positioned.step')),('front_insert_original_benchmark',load('center-battery/out-latch/original-front-insert-benchmark.step'))]
for n,q in parts:
 before=center.Volume();center=cut(center,q);assert valid(center);r=dict(part='center',stage=n,removed_mm3=before-center.Volume(),actual_valid=center.isValid(),solids=len(center.Solids()));rows.append(r);print(r,flush=True)
before=center.Volume();a=cut(center,t);assert valid(a);r=dict(part='center',stage='shared_route',removed_mm3=before-a.Volume(),actual_valid=a.isValid(),solids=len(a.Solids()));rows.append(r);print(r,flush=True);cq.exporters.export(a,str(out/'center-hardware-shared-route.step'));a.exportStl(str(out/'center-hardware-shared-route-RAW.stl'),.035,.12,relative=False)
(out/'integration-report.json').write_text(json.dumps(dict(rows=rows,scope='representative sides and actual center hardware cut, not all 36 key crossings or actual electrical network, not full M4 rear joint'),indent=2))
