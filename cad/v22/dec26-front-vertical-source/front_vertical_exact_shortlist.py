from integrate_full_direct import *
from front_vertical_lap_coupon import Lap,hardware,lap_mask
from pathlib import Path
import json
root=Path('../../porta-geometry');stock=load(root/'deliver/native-outer-stock.step');neg=load(Path('../../negative-refinement/v9-final-checkpoint/negative-0.05.step'));ks=[(str(i),neg.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0))) for i,k in enumerate(keys())]
paths=[root/'wiring-native/out'/n for n in ['source-front-transverse-groove-tool.step','right-top-row-miter-tool.step','right-row-1-miter-tool.step','right-row-0-miter-tool.step','right-thumb-all-stacked-miter-tool.step']]+[Path('../../center-regular-u/out/'+n) for n in ['row-0-nominal-center-tool.step','row-1-nominal-center-tool.step','row2-with-source-informed-center-mouth-tool.step']]+[Path('../../center-thumb-u/out/thumb-native-center-tool.step')]+list((root/'wiring-native/out').glob('sketch*-front-access-source-tool.step'))
routes=[]
for path in paths:
 q=cq.importers.importStep(str(path)).val();assert q.isValid();routes.extend((path.name,s) for s in q.Solids());
 if path.name=='source-front-transverse-groove-tool.step' or 'front-access-source-tool' in path.name:routes.extend((path.name+' reflected-left',s.mirror('YZ')) for s in q.Solids())
plates=[load(Path('../../hidden-plates/out/base-plate-'+str(i)+'.step')) for i in (0,1)]
print('loaded exact native source',len(routes),flush=True)
def exactov(a,b):
 q=intersect_safe(a,b);return 0 if q is None else q.Volume(1e-8)
rows=[]
cand=json.loads(Path('front-vertical-access-grid.json').read_text());cand=sorted([d for d in cand if d['d']>=4.5 and abs(d['seat']-5.5)<1e-6],key=lambda d:(abs(d['y']+18.5),abs(d['d']-4.75)));
for d in cand[:5]:
 x,y,seat=d['x'],d['y'],d['seat'];p=Lap(x=0,seat=seat);tr=lambda q:q.translate(V(x,y,0));h,sh,pi,g,bg,screw,driver,heater=[tr(q) for q in hardware(p)]
 # Conservative full max radius guard +0.8 along all source routes/access.
 guard=cq.Solid.makeCylinder(4.95,seat+8.4+1.6,V(x,y,-.8));wire=[]
 for n,w in routes:
  ov=exactov(guard,w)
  if ov>1e-6:wire.append((n,ov))
 print('candidate route',x,y,seat,wire,flush=True)
 if wire:continue
 key=[]
 for n,w in ks:
  ov=sum(exactov(q,w) for q in [h,sh,pi,g,bg]);
  if ov>1e-6:key.append((n,ov))
 outside=sum(q.intersect(box(-200,200,-110,85,0,30)).cut(stock).Volume() for q in [h,sh,pi,g,bg]);mouth=cq.Solid.makeCylinder(4.15,.05,V(x,y,-.05));cover=sum(exactov(mouth,q) for q in plates)/mouth.Volume(1e-8)*100
 d.update(key_exact=key,stock_missing=outside,plate_coverage=cover,wire_guard_exact=wire);print('native exact result',json.dumps(d),flush=True);rows.append(d);Path('front-vertical-exact-shortlist.json').write_text(json.dumps(rows,indent=2))
 if not key and outside<1e-5 and cover>99.999:break
