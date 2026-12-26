"""Resume actual native compact center population with conservative analytic seam
and bounding-box prefilter; disjoint locations cannot intersect center stock.
Source cutter/marker, actual generated exact native center and approved new flat
M4 roof unchanged. Resume from saved actual BRep checkpoint right key3.
"""
from populate_compact36 import *
from itertools import product
from math import radians,cos,sin
f=candidate(16.5);keys=build_layout(f);out=Path('full-population-flat/center');T=common(load('porta-geometry/lower-v9a/generated-native-negative.step'),cq.Solid.makeBox(60,60,30.1,V(-30,-30,-20)));assert valid(T);bb=T.BoundingBox();segs=[e.BoundingBox() for e in seam_path(f)[1]]
checkpoint=out/'checkpoint-right-03.step';s=cq.importers.importStep(str(checkpoint)).solids().val();assert valid(s);prior=json.loads((out/'progress.json').read_text());(out/'pre-resume-progress.json').write_text(json.dumps(prior,indent=2));report={'part':'center','status':'in_progress','rows':prior['rows'][:3],'resume_exact_native_checkpoint':checkpoint.name,'prefilter':'complete analytic native seam edge AABBs for candidate tool Y range, full source gap conservative .1; transformed bounding rectangle, only skip if strictly outside native center envelope'}
def save():(out/'progress.json').write_text(json.dumps(report,indent=2))
for h in ['right','left']:
 for i,k in enumerate(keys):
  if h=='right' and i<3:continue
  sg=1 if h=='right' else -1;px=sg*k['x'];py=k['y'];a=radians(sg*k['rotation']);cc,ss=cos(a),sin(a);ps=[(px+cc*x-ss*y,py+ss*x+cc*y) for x,y in product([bb.xmin,bb.xmax],[bb.ymin,bb.ymax])];xmin=min(x for x,y in ps);xmax=max(x for x,y in ps);ymin=min(y for x,y in ps);ymax=max(y for x,y in ps);bounds=[b.xmax for b in segs if b.ymin<=ymax+.1 and b.ymax>=ymin-.1];cx=max(bounds)+.1 if bounds else 0
  if (xmin>cx if h=='right' else xmax<-cx):report['rows'].append(dict(hand=h,key=i+1,status='disjoint conservative native seam bound',bound_mm=cx));save();continue
  n=placed(T,k,h);v=overlap(s,n);m=marker(k,h)
  if v<=1e-7:report['rows'].append(dict(hand=h,key=i+1,status='exact no overlap',volume_mm3=v));save();continue
  b=overlap(s,m);before=s.Volume();a=cut(s,n);ok=valid(a);after=overlap(a,m) if ok else None;r=dict(hand=h,key=i+1,status='actual native cut' if ok else 'blocked',removed_mm3=before-a.Volume(),valid=ok,solids=len(a.Solids()),marker_before_mm3=b,marker_after_mm3=after);report['rows'].append(r);print(r,flush=True);save();assert ok and abs(b-after)<1e-7;s=a;cq.exporters.export(s,str(out/f'checkpoint-{h}-{i+1:02}.step'))
well,_=build_rounded_well(f);rim,_=build_rim(f)
for h in ['right','left']:
 for n,t in [('well',well),('rim',rim)]:
  t=t if h=='right' else t.mirror('YZ');v=overlap(s,t)
  if v<=1e-7:continue
  a=cut(s,t);assert valid(a);report['rows'].append(dict(stage=n,hand=h,removed_mm3=s.Volume()-a.Volume()));print(n,h,s.Volume()-a.Volume(),flush=True);s=a;save()
step=out/'center-full-native.step';cq.exporters.export(s,str(step));s.exportStl(str(out/'center-full-native-RAW.stl'),.025,.1,relative=False);report['status']='actual full compact center native lower/cap crossovers with approved flat M4/shared route';report['final_volume_mm3']=s.Volume();save()
