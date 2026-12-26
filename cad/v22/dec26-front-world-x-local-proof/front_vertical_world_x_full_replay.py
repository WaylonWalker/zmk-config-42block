"""Complete actual source replay of verified world-X front native station.
Blocked until source local exact wall, extraction, hardware and source key guards pass.
Preserve source rear proof by using its complete successor, not stale operand.
"""
from front_vertical_all_corridor_ownership import *
import gc,ctypes,sys
mode=sys.argv[1]
assert mode in ('center','side')
root=Path('front-vertical-world-x-wall-inmemory-proof');old=root;hw=Path('front-vertical-all-corridor-ownership-proof')
prior=Path('rear-explicit-full-right-proof')/(mode+'-REAR-EXPLICIT-REVIEW.step')
out=Path('front-vertical-world-x-full-right-proof');out.mkdir(exist_ok=True)
report=json.loads((root/'report.json').read_text());assert report['cap_loss']<1e-5 and min(v for _,v in report['wire_wall'])>=.8 and max(v for _,v in report['extraction'])<1e-5
assert max(report['fit']['screw']+[report['fit']['driver'],report['fit']['heater'],report['fit']['mating']])<1e-5
assert prior.exists()
q=load(prior);print('full source successor',mode,prior,flush=True)
steps=[('cut',root/'center-clearance.step'),('guard',hw/'bg.step'),('cut',hw/'h.step'),('cut',hw/'sh.step')] if mode=='center' else [('add',hw/'g.step'),('add',old/'side-transfer.step'),('add',old/'gap-restore.step'),('guard',hw/'g.step'),('cut',hw/'pi.step')]
for i,(op,path) in enumerate(steps):
 stage=out/(mode+'-'+str(i)+'-'+path.stem+'.step')
 if stage.exists():q=cq.importers.importStep(str(stage)).val();assert q.isValid();print('resumed',stage,flush=True);continue
 t=cq.importers.importStep(str(path)).val();assert t.isValid() and t.Solids()
 if op=='cut':q=checked_cut(q,t,mode+' '+path.stem)
 elif op=='add':
  for j,s in enumerate(t.Solids()):q=checked_add(q,s,mode+' '+path.stem+' '+str(j))
 else:
  missing=t.cut(q).Volume();print('full positive guard missing',missing,flush=True);assert missing<1e-5
 assert q.isValid()
 # Intermediate positive transfer can be detached until explicitly authored slit bridge.
 if mode=='center' or i>=2:assert len(q.Solids())==1
 cq.exporters.export(q,str(stage));print('SAVED',stage,flush=True)
 del t;gc.collect()
 try:ctypes.CDLL('libc.so.6').malloc_trim(0)
 except:pass
parts=['screw','driver'] if mode=='center' else ['screw','heater'];fit={n:overlaps(q,cq.importers.importStep(str(hw/(n+'.step'))).val()) for n in parts};print('FIT',mode,fit,flush=True);assert max(fit.values())<1e-5
final=out/(mode+'-FRONT-REAR-REVIEW.step');cq.exporters.export(q,str(final));stl=out/(mode+'-FRONT-REAR-RAW-REVIEW.stl');q.exportStl(str(stl),.025,.1)
sys.path.insert(0,'../../integration');from raw_mesh_audit import mesh_audit
r=mesh_audit(stl);print('RAW',mode,r,flush=True);(out/(mode+'-report.json')).write_text(json.dumps(dict(source=str(prior),fit=fit,raw=r,status='full actual one part front+rear native proof; other body matching and physical support gates required'),indent=2))
