"""Additive report-aware wrapper around the committed bounded joined42 preflight.
No new geometry, tolerances, case cuts, alternate pose or physical release.
Only --execute invokes native kernel. Keep original adapter unchanged.
"""
import argparse,hashlib,importlib,json,math,sys
from pathlib import Path
ADAPTER_SHA='e4df80f9bdd094356626554d4ff76f8039145971'
SELECTOR_SHA='8b327179105b790582df7e88c08a880b4012606e'
def check(x,m):
 if not x:raise ValueError(m)
def blob(p):
 b=p.read_bytes();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def adapter(directory):
 d=Path(directory).resolve()
 check(blob(d/'native_preflight.py')==ADAPTER_SHA and blob(d/'selector.py')==SELECTOR_SHA,'unexpected original adapter source')
 sys.path.insert(0,str(d))
 a=importlib.import_module('native_preflight')
 check(Path(a.__file__).resolve()==d/'native_preflight.py','unexpected imported adapter')
 check(Path(a.S.__file__).resolve()==d/'selector.py','unexpected imported selector')
 return a
def report_gate(algo,gravity,rows,label):
 """Use native report; missing methods or invalid value is fatal, never pass.
 OCP 7.8.1 BOPAlgo_BOP has no IsDone; successful Perform return and explicit
 report are the actual completion API. Check IsDone whenever exposed.
 """
 row={'label':label,'operation':'common','completed':False,'status':'failed_closed'}
 rows.append(row)
 try:
  row['native_default_fuzzy']=algo.FuzzyValue()
  algo.Perform()
  row['completed']=True
  has_done=callable(getattr(algo,'IsDone',None))
  row['status_api']='Perform + GetReport + HasErrors/HasWarnings'+(' + IsDone' if has_done else ' (BOPAlgo_BOP binding has no IsDone)')
  row['is_done']=algo.IsDone() if has_done else None
  if has_done:check(row['is_done'] is True,'native IsDone false')
  row['has_errors']=algo.HasErrors();row['has_warnings']=algo.HasWarnings()
  check(type(row['has_errors']) is bool and type(row['has_warnings']) is bool,'non-boolean native report status')
  rep=algo.GetReport()
  check(rep is not None,'missing native report')
  for name,g in [('warning_count',gravity.Message_Warning),('alarms',gravity.Message_Alarm),('failures',gravity.Message_Fail)]:
   n=rep.GetAlerts(g).Extent();check(type(n) is int and n>=0,'invalid native alert count');row[name]=n
  row['native_final_fuzzy']=algo.FuzzyValue()
  check(math.isfinite(row['native_default_fuzzy']) and row['native_default_fuzzy']==row['native_final_fuzzy'],'native fuzzy changed/nonfinite')
  check(not row['has_errors'] and not row['has_warnings'] and all(row[k]==0 for k in ('warning_count','alarms','failures')),'native BOP has errors/warnings/alerts')
  shape=algo.Shape();check(not shape.IsNull(),'native common null result')
  row['null_result']=False
  return shape,row
 except Exception as e:
  row['error']=f'{type(e).__name__}: {e}'
  raise
def native_screen(A,c,root,manifest,repo,rows):
 p,m,files=A.inputs(c,root,manifest);repo=Path(repo).resolve()
 import cadquery as cq
 from OCP.BOPAlgo import BOPAlgo_BOP,BOPAlgo_Operation
 from OCP.TopTools import TopTools_ListOfShape
 from OCP.Message import Message_Gravity
 mount=A.verified_module(repo,'mount');layout=A.verified_module(repo,'layout')['build']()
 check(len(layout)==21,'original source layout count changed')
 def exact_common(a,b,label):
  args,tools=TopTools_ListOfShape(),TopTools_ListOfShape()
  args.Append(a.wrapped);tools.Append(b.wrapped)
  op=BOPAlgo_BOP();op.SetArguments(args);op.SetTools(tools)
  op.SetOperation(BOPAlgo_Operation.BOPAlgo_COMMON);op.SetRunParallel(False)
  raw,row=report_gate(op,Message_Gravity,rows,label)
  try:
   shape=cq.Shape.cast(raw);row['valid_result']=shape.isValid()
   check(row['valid_result'] is True,'invalid native common; reject')
   ss=shape.Solids();v=sum(x.Volume(1e-8) for x in ss)
   check(math.isfinite(v) and v>=0,'invalid common volume')
   row.update(status='native_pass',result_solids=len(ss),volume_mm3=v,parallel=False)
   return shape,v
  except Exception as e:
   row.update(status='failed_closed',error=f'{type(e).__name__}: {e}');raise
 def common(a,b,label):
  x=a.BoundingBox();y=b.BoundingBox()
  if any((x.xmax<y.xmin,y.xmax<x.xmin,x.ymax<y.ymin,y.ymax<x.ymin,x.zmax<y.zmin,y.zmax<x.zmin)):
   rows.append({'label':label,'operation':'bbox_disjoint','status':'strict_disjoint_no_native_call','volume_mm3':0.0})
   return 0.0
  return exact_common(a,b,label)[1]
 def load(f):
  s=cq.importers.importStep(str(f)).val();check(s.isValid() and len(s.Solids())==1,'invalid/non-single native input '+f.name);return s
 s={k:load(v)for k,v in files.items()}
 q=mount['mount'](s['holder_local'],p['edge'],p['hand'],p['pose']['translation_mm'])
 clip=cq.Solid.makeBox(400,300,23,cq.Vector(-200,-150,0))
 req,_=exact_common(q,clip,'holder_clip')
 check(req.isValid()and len(req.Solids())==1,'invalid clipped holder')
 stock=common(req,s['selected_stock_world'],'selected_stock')
 vol=req.Volume(1e-8);check(math.isfinite(vol)and vol>0,'invalid required volume')
 hits=[]
 for hand in ('left','right'):
  for i,k in enumerate(layout,1):
   x=k['x']if hand=='right'else -k['x'];a=k['rotation']if hand=='right'else -k['rotation']
   t=s['full_v9a_negative_local'].rotate((0,0,0),(0,0,1),a).translate((x,k['y'],0))
   v=common(req,t,f'key_{hand}_{i:02d}')
   if v>1e-6:hits.append(dict(hand=hand,key=i,volume_mm3=v))
 ctr={k:common(req,s[k],k)for k in A.ROLES if k.endswith('_cutter_world')}
 passed=abs(vol-stock)<1e-6 and not hits and all(v<1e-6 for v in ctr.values())
 return {**p,'native_result':dict(status='bounded_screen_clear'if passed else 'rejected',selected_required_stock_volume_mm3=vol,selected_native_stock_common_mm3=stock,outside_stock_mm3=vol-stock,exact_v9a_key_overlaps=hits,center_cutter_overlaps_mm3=ctr,input_manifest_sha256=A.sha(Path(manifest).read_bytes()),input_sha256s={k:v['sha256']for k,v in m['inputs'].items()}),'full_case_hardware_integrated':False,'physical_release':False}
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--adapter-dir',required=True,type=Path);a.add_argument('--config',required=True,type=Path);a.add_argument('--repo',type=Path);a.add_argument('--artifact-root',type=Path);a.add_argument('--input-manifest',type=Path);a.add_argument('--report',type=Path);a.add_argument('--execute',action='store_true');u=a.parse_args()
 A=adapter(u.adapter_dir);c=A.S.read(u.config)
 if not u.execute:print(json.dumps(A.plan(c),indent=2));return 0
 check(u.repo and u.artifact_root and u.input_manifest and u.report,'explicit native inputs, source checkout and new report required')
 check(not u.report.exists(),'refuse overwriting native evidence')
 rows=[];out={'scope':'historical bounded static native stock/key/center cutter only; reset R6 absent; no full assembly/harness/USB plug or release proof','adapter_git_blob_sha':ADAPTER_SHA,'physical_release':False,'case_cut':False,'native_operations':rows}
 try:
  out.update(native_screen(A,c,u.artifact_root,u.input_manifest,u.repo,rows))
  out['status']=out['native_result']['status'];code=0 if out['status']=='bounded_screen_clear'else 1
 except Exception as e:
  out.update(status='failed_closed',error=f'{type(e).__name__}: {e}',native_result=None);code=2
 with u.report.open('x') as f:json.dump(out,f,indent=2,allow_nan=False);f.write('\n')
 print(json.dumps(out,indent=2,allow_nan=False));return code
if __name__=='__main__':raise SystemExit(main())
