"""Full native actual right-rear M4 feature replay from verified explicit native local operands.
Memory bounded one parent body, checkpoint each adaptive-conserved operation; no source geometry imports beyond own generated native checkpoint.
"""
from rear_direct_ownership import checked_add,checked_cut,strictvol
from integrate_full_direct import *
from pathlib import Path
import gc,ctypes,sys,json
src=Path('rear-explicit-native-feature-proof');out=Path('rear-explicit-full-right-proof');out.mkdir(exist_ok=True)
mode=sys.argv[1];base=Path('../../battery-source-corridor/out/center-source-front-access-review.step') if mode=='center' else Path('../../porta-geometry/wiring-native/out/right-source-access-controller-functional.step')
if mode not in ('center','side'):raise ValueError(mode)
steps=[('cut','side_scarf_clear'),('add','center_scarf'),('add','locator'),('add','insert_guard'),('guard','insert_guard'),('cut','pilot'),('cut','entry')] if mode=='center' else [('cut','center_scarf_clear'),('cut','locator_pocket'),('cut','side_boss_relief'),('add','side_scarf'),('add','bearing_guard'),('guard','bearing_guard'),('cut','access'),('cut','shaft')]
def imp(n):return cq.importers.importStep(str(src/(n+'.step'))).val()
q=load(base);print('loaded full native',mode,base,flush=True)
for i,(action,n) in enumerate(steps):
  stage=out/(mode+'-'+str(i)+'-'+n+'.step');s=imp(n);assert s.isValid() and s.Solids()
  if stage.exists():q=load(stage);print('resumed exact previous valid stage',stage,flush=True);continue
  if action=='guard':
    missing=s.cut(q).Volume();print(mode,'full positive guard missing',missing,flush=True);assert missing<1e-5
  else:q=checked_add(q,s,mode+' '+n) if action=='add' else checked_cut(q,s,mode+' '+n)
  assert q.isValid() and len(q.Solids())==1,(mode,n,len(q.Solids()));cq.exporters.export(q,str(stage));print('SAVED',stage,flush=True)
  del s;gc.collect();
  try:ctypes.CDLL('libc.so.6').malloc_trim(0)
  except:pass
screw=imp('screw');driver=imp('driver');heater=imp('heater');fit={'screw_overlap':overlaps(q,screw),'driver_overlap':overlaps(q,driver),'heater_overlap':overlaps(q,heater) if mode=='center' else None};print('FIT',mode,fit,flush=True)
assert max(v for v in fit.values() if v is not None)<1e-5
final=out/(mode+'-REAR-EXPLICIT-REVIEW.step');cq.exporters.export(q,str(final));stl=out/(mode+'-REAR-EXPLICIT-RAW-REVIEW.stl');q.exportStl(str(stl),.025,.1)
sys.path.insert(0,'../../integration');from raw_mesh_audit import mesh_audit
r=mesh_audit(stl);print('RAW',mode,r,flush=True);(out/(mode+'-report.json')).write_text(json.dumps(dict(source=str(base),fit=fit,raw=r,status='full right-rear single part native proof; opposite part mating still required'),indent=2))
