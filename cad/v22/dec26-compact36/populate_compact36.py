"""Actual full 18/hand native original-equivalent V9a compact case population.
Source lower cutter frozen, exact .05 marker unchanged, source rounded well/rim,
new independently guarded shared route. No source original CAD operation input.
"""
from family import *
from family_proof import cut,common,valid,placed
from compact_screen import load,candidate,overlap
from family_rim import build_rim
from pathlib import Path
import sys,json,time
sys.path.insert(0,str(Path('../porta-geometry').resolve()));from lower_integration_v9 import marker

def main(hand,out_base='full-population',center_path=None):
 f=candidate(16.5);keys=build_layout(f);root=Path('proof-16.5/narrow36');out=Path(out_base)/hand;out.mkdir(parents=True,exist_ok=True)
 src=load('porta-geometry/lower-v9a/generated-native-negative.step');T=common(src,cq.Solid.makeBox(60,60,30.1,V(-30,-30,-20)));assert valid(T);channel=cq.importers.importStep('shared-route/shared-center-route.step').solids().val();rim,_=build_rim(f);well,_=build_rounded_well(f)
 if hand=='center':
  path=Path(center_path or 'shared-route/integrated/center-hardware-shared-route.step')
  for _ in range(120):
   if path.exists() and path.stat().st_size>0:break
   time.sleep(2)
  s=cq.importers.importStep(str(path)).solids().val();hs=['right','left']
 else:s=cq.importers.importStep(str(root/(hand+'-well.step'))).solids().val();hs=[hand]
 assert valid(s);report={'part':hand,'status':'in_progress','rows':[]};p=out/'progress.json'
 def save():p.write_text(json.dumps(report,indent=2))
 for h in hs:
  for i,k in enumerate(keys):
   n=placed(T,k,h);v=overlap(s,n);m=marker(k,h)
   if v<=1e-7:report['rows'].append(dict(hand=h,key=i+1,status='disjoint',volume_mm3=v));continue
   b=overlap(s,m);before=s.Volume();a=cut(s,n);ok=valid(a);after=overlap(a,m) if ok else None;r=dict(hand=h,key=i+1,status='actual native cut' if ok else 'blocked',removed_mm3=before-a.Volume(),valid=ok,solids=len(a.Solids()),marker_before_mm3=b,marker_after_mm3=after);report['rows'].append(r);print(r,flush=True);save();assert ok and abs(b-after)<1e-7
   s=a
   if i%3==2:cq.exporters.export(s,str(out/f'checkpoint-{h}-{i+1:02}.step'))
 if hand=='center':
  for h in hs:
   for n,t in [('well',well),('rim',rim)]:
    t=t if h=='right' else t.mirror('YZ');v=overlap(s,t)
    if v<=1e-7:continue
    a=cut(s,t);assert valid(a);report['rows'].append(dict(stage=n,hand=h,removed_mm3=s.Volume()-a.Volume()));s=a;save()
 else:
  for n,t in [('rim',rim if hand=='right' else rim.mirror('YZ')),('shared_route',channel)]:
   before=s.Volume();guards=[overlap(s,marker(k,hand)) for k in keys];a=cut(s,t);assert valid(a);after=[overlap(a,marker(k,hand)) for k in keys];assert max(abs(x-y) for x,y in zip(guards,after))<1e-7
   report['rows'].append(dict(stage=n,removed_mm3=before-a.Volume(),valid=True,marker_max_change_mm3=max(abs(x-y) for x,y in zip(guards,after))));s=a;save()
 step=out/(hand+'-full-native.step');cq.exporters.export(s,str(step));s.exportStl(str(out/(hand+'-full-native-RAW.stl')),.025 if hand=='center' else .035,.1 if hand=='center' else .12,relative=False);report['status']='actual full native BRep population and guarded shared route';report['final_volume_mm3']=s.Volume();save()
if __name__=='__main__':main(sys.argv[1])
