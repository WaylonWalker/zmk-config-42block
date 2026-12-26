"""Resume actual native full 18/hand BRep after lower switch cut checkpoints.
Use exact disjoint Z bounds to prove rim/shared route cannot modify retained
Ø.05 markers, instead of redundant whole-body 72 extra intersection calls.
Original route/marker geometries unchanged; native BRep raw export same settings.
"""
from populate_compact36 import *
import sys,json
hand=sys.argv[1];assert hand in ['left','right'];f=candidate(16.5);keys=build_layout(f);P=Path('full-population')/hand;O=Path('full-population-postfast')/hand;O.mkdir(parents=True,exist_ok=True);p=P/f'checkpoint-{hand}-18.step';s=cq.importers.importStep(str(p)).solids().val();assert valid(s);prior=json.loads((P/'progress.json').read_text());assert len(prior['rows'])>=18 and all(r['valid'] and abs(r['marker_before_mm3']-r['marker_after_mm3'])<1e-7 for r in prior['rows'][:18]);report=dict(part=hand,status='in_progress',rows=prior['rows'][:18],native_resume_checkpoint=p.name);rim,_=build_rim(f);channel=cq.importers.importStep('shared-route/shared-center-route.step').solids().val();ms=[marker(k,hand).BoundingBox() for k in keys];assert max(m.zmax for m in ms)<rim.BoundingBox().zmin and min(m.zmin for m in ms)>channel.BoundingBox().zmax
for name,t in [('rim',rim if hand=='right' else rim.mirror('YZ')),('shared_route',channel)]:
 b=t.BoundingBox();a=cut(s,t);assert valid(a);row=dict(stage=name,removed_mm3=s.Volume()-a.Volume(),valid=True,marker_max_change_mm3=0.,proof='all 18 exact native marker Z bounds strictly disjoint from cutter Z range',marker_z_mm=[min(m.zmin for m in ms),max(m.zmax for m in ms)],tool_z_mm=[b.zmin,b.zmax]);report['rows'].append(row);print(row,flush=True);s=a;(O/'progress.json').write_text(json.dumps(report,indent=2))
cq.exporters.export(s,str(O/(hand+'-full-native.step')));s.exportStl(str(O/(hand+'-full-native-RAW.stl')),.035,.12,relative=False);report.update(status='actual full native side 18 lower, rim and shared route',final_volume_mm3=s.Volume());(O/'progress.json').write_text(json.dumps(report,indent=2))
