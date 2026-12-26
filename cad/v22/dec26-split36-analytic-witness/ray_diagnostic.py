"""Direct native face/ray/trim witness, separate from strict Boolean material gate.
No operation changes actual BRep or performs solid Boolean in actual diagnostic.
"""
import argparse,hashlib,json,math,os,pathlib,resource,subprocess,sys,zipfile,itertools
P=pathlib.Path
PAIR_SHA='09301dbf1abeb473e7d0d97b80b516af4d3eb9a6a82f0defe44f55540d4049c5'
PLAN_SHA='06e2861aa9dc176c91dc4ef17c1fcc50029a5334da5eb9865de88278974b2351'
SOURCE_COMMIT='292068269377e65fe2867020d0273df28f8c79d2'
SOURCE_DIGEST='0114ef866fce02d0d7aff636c6b6ff380fb9fa4ac74318eff362749de0c2260c'
RAY_TOL=1e-7
WITNESS_LIMIT=1e-4  # original STEP bounds criterion; NOT material equivalence tolerance
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def need(q,s):
 if not q:raise ValueError(s)
def write(p,x):
 p.parent.mkdir(parents=True,exist_ok=True);tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');tmp.replace(p)
def pxyz(p):return [p.X(),p.Y(),p.Z()]
def face_sig(face):
 from OCP.BRepAdaptor import BRepAdaptor_Surface,BRepAdaptor_Curve
 from OCP.BRepTools import BRepTools
 from OCP.TopExp import TopExp
 from OCP.TopTools import TopTools_IndexedMapOfShape
 from OCP.TopAbs import TopAbs_WIRE,TopAbs_EDGE
 from OCP.TopoDS import TopoDS
 from OCP.BRep import BRep_Tool
 adaptor=BRepAdaptor_Surface(face)
 wm=TopTools_IndexedMapOfShape();em=TopTools_IndexedMapOfShape()
 TopExp.MapShapes_s(face,TopAbs_WIRE,wm);TopExp.MapShapes_s(face,TopAbs_EDGE,em)
 edges=[]
 for j in range(1,em.Extent()+1):
  e=TopoDS.Edge_s(em.FindKey(j))
  if BRep_Tool.Degenerated_s(e):
   edges.append(dict(curve_type='degenerated',orientation=e.Orientation().name));continue
  c=BRepAdaptor_Curve(e);u,v=c.FirstParameter(),c.LastParameter()
  entry=dict(curve_type=c.GetType().name,orientation=e.Orientation().name,parameter_range=[u,v],endpoints_mm=[pxyz(c.Value(u)),pxyz(c.Value(v))])
  edges.append(entry)
 # Trim signature is a diagnostic inventory; orientation and parameters may differ under equivalent STEP representation.
 return dict(surface_type=adaptor.GetType().name,face_orientation=face.Orientation().name,uv_bounds=list(BRepTools.UVBounds_s(face)),trim_wire_count=wm.Extent(),trim_edge_count=em.Extent(),edge_curve_type_counts={k:sum(e['curve_type']==k for e in edges)for k in sorted({e['curve_type']for e in edges})},edges=edges)
class Intersector:
 def __init__(self,shape):
  from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector
  from OCP.TopExp import TopExp
  from OCP.TopTools import TopTools_IndexedMapOfShape
  from OCP.TopAbs import TopAbs_FACE
  self.i=IntCurvesFace_ShapeIntersector();self.i.Load(shape.wrapped,RAY_TOL)
  self.map=TopTools_IndexedMapOfShape();TopExp.MapShapes_s(shape.wrapped,TopAbs_FACE,self.map)
  self.faces={}
 def ray(self,axis,anchor,lo,hi,window):
  from OCP.gp import gp_Lin,gp_Pnt,gp_Dir
  from OCP.BRepAdaptor import BRepAdaptor_Surface
  from OCP.BRepLProp import BRepLProp_SLProps
  q=list(anchor);q[axis]=lo;v=[0.,0.,0.];v[axis]=1.
  self.i.Perform(gp_Lin(gp_Pnt(*q),gp_Dir(*v)),0.,hi-lo)
  if not self.i.IsDone():return dict(status='ambiguous',reasons=['native intersector not done'],events=[],intervals=[])
  events=[];reasons=[]
  for j in range(1,self.i.NbPnt()+1):
   f=self.i.Face(j);idx=self.map.FindIndex(f)
   # Map ordinal is local to each representation, never a claim of cross-input face identity.
   if idx<=0:reasons.append('unmapped hit face')
   if str(idx) not in self.faces:
    try:self.faces[str(idx)]=face_sig(f)
    except Exception as e:self.faces[str(idx)]={'signature_error':type(e).__name__};reasons.append('face trim signature unavailable')
   sig=self.faces[str(idx)]
   t=lo+self.i.WParameter(j);point=pxyz(self.i.Pnt(j));state=self.i.State(j).name;transition=self.i.Transition(j).name
   u=self.i.UParameter(j);v0=self.i.VParameter(j)
   normal=None
   try:
    props=BRepLProp_SLProps(BRepAdaptor_Surface(f),u,v0,1,RAY_TOL)
    if props.IsNormalDefined():
     normal=pxyz(props.Normal())
     if f.Orientation().name=='TopAbs_REVERSED':normal=[-x for x in normal]
   except Exception:pass
   e=dict(parameter_mm=t,point_mm=point,state=state,transition=transition,normal=normal,uv=[u,v0],face_local_index=idx,surface_type=sig.get('surface_type'),trim_edge_count=sig.get('trim_edge_count'),trim_wire_count=sig.get('trim_wire_count'),edge_curve_type_counts=sig.get('edge_curve_type_counts'))
   events.append(e)
   if state!='TopAbs_IN':reasons.append('face boundary/unknown hit')
   if transition not in ('IntCurveSurface_In','IntCurveSurface_Out'):reasons.append('tangent/unknown transition')
   if normal is None or abs(normal[axis])<=RAY_TOL:reasons.append('undefined or tangent normal')
   elif transition=='IntCurveSurface_In' and normal[axis]>=0 or transition=='IntCurveSurface_Out' and normal[axis]<=0:reasons.append('orientation disagrees with crossing')
  events.sort(key=lambda e:e['parameter_mm'])
  if any(b['parameter_mm']-a['parameter_mm']<=RAY_TOL for a,b in zip(events,events[1:])):reasons.append('coincident/near-duplicate crossing: never deduplicated')
  intervals=[];inside=False;start=None
  for e in events:
   tr=e['transition']
   if not inside and tr=='IntCurveSurface_In':inside=True;start=e['parameter_mm']
   elif inside and tr=='IntCurveSurface_Out':inside=False;intervals.append([start,e['parameter_mm']]);start=None
   else:reasons.append('crossing parity not strict alternating enter/exit')
  if inside:reasons.append('ray did not finish outside native bounds')
  # Boundary event intervals are clipped analytically to diagnostic cell, not native solid Boolean.
  cropped=[]
  for l,h in intervals:
   q0=max(l,window[0]);q1=min(h,window[1])
   if q1>q0:cropped.append([q0,q1])
  return dict(status='ambiguous' if reasons else 'clear',reasons=sorted(set(reasons)),events=events,intervals=intervals,cell_intervals=cropped)
def compare(a,b,window):
 if a['status']!='clear' or b['status']!='clear':
  return dict(status='ambiguous',before_reasons=a['reasons'],after_reasons=b['reasons'])
 x=a['cell_intervals'];y=b['cell_intervals']
 if len(x)!=len(y):return dict(status='interval_count_mismatch',before_count=len(x),after_count=len(y))
 intervals=[dict(before=u,after=v,delta_mm=[v[j]-u[j] for j in range(2)])for u,v in zip(x,y)]
 maxd=max([abs(t)for i in intervals for t in i['delta_mm']]or[0.])
 # Also compare actual non-tangent hit events within cell, not just occupancy length.
 ea=[e for e in a['events'] if window[0]<=e['parameter_mm']<=window[1]]
 eb=[e for e in b['events'] if window[0]<=e['parameter_mm']<=window[1]]
 if len(ea)!=len(eb):return dict(status='crossing_count_mismatch',intervals=intervals,max_interval_endpoint_delta_mm=maxd,before_hits=len(ea),after_hits=len(eb))
 hit=[];topology_changed=False;norm_max=0.
 for u,v in zip(ea,eb):
  same_orientation=u['transition']==v['transition']
  sig_fields=['surface_type','trim_edge_count','trim_wire_count','edge_curve_type_counts']
  sig_same=all(u[k]==v[k] for k in sig_fields)
  nd=math.sqrt(sum((x-y)**2 for x,y in zip(u['normal'],v['normal'])))
  norm_max=max(nd,norm_max)
  topology_changed|=not(sig_same and same_orientation)
  hit.append(dict(before_local_face=u['face_local_index'],after_local_face=v['face_local_index'],delta_mm=v['parameter_mm']-u['parameter_mm'],same_orientation=same_orientation,trim_inventory_signature_same=sig_same,normal_vector_delta=nd))
 status='witness_agrees' if maxd<=WITNESS_LIMIT and all(abs(h['delta_mm'])<=WITNESS_LIMIT and h['same_orientation'] for h in hit) else 'witness_mismatch'
 return dict(status=status,intervals=intervals,max_interval_endpoint_delta_mm=maxd,hits=hit,trim_inventory_signature_changed=topology_changed,max_normal_vector_delta=norm_max)
def make_rays(plan):
 cell=next(c for c in plan['cells'] if c['id']=='X03Y08');b=cell['bounds_mm'];g=plan['guard_plan']['retained_source_markers'][0];x,y,_=g['pose'];mx,my=g['marker_world_xy']
 rows=[]
 def add(name,axis,anchor):
  rows.append(dict(ray_id=name,axis=axis,anchor=anchor,window=[b[axis],b[axis+3]],line=[plan['cover_bounds_mm'][axis],plan['cover_bounds_mm'][axis+3]]))
 # Coarse deterministic offset grid avoids nominal exact symmetry planes.
 for i,j in itertools.product(range(4),range(4)):
  add(f'z_grid_{i}_{j}',2,[b[0]+(i+.37)*(b[3]-b[0])/4,b[1]+(j+.53)*(b[4]-b[1])/4,0.])
 # Actual original source marker and nearby retained/void controls (no new geometry).
 for dx,dy in [(0,0),(.015,0),(-.015,0),(.03,0),(-.03,0),(0,.015),(0,-.015),(0,.03),(0,-.03)]:
  add(f'z_marker_{dx:+.3f}_{dy:+.3f}',2,[mx+dx,my+dy,0.])
 # Source-key local vertical transition heights, intentionally slightly off exact tangent planes.
 for z in [.11,1.21,2.21,2.36,2.59,2.69,3.34,7.34,8.34,10.09,22.79]:
  add(f'x_section_{z:.2f}',0,[0.,y+1.127,z])
  add(f'y_section_{z:.2f}',1,[x+1.127,0.,z])
 return rows
def load_pair(pair,planpath,out):
 need(sha(pair)==PAIR_SHA and sha(planpath)==PLAN_SHA,'durable pair/plan hash mismatch')
 plan=json.loads(planpath.read_text())
 with zipfile.ZipFile(pair) as z:
  need(z.testzip() is None,'pair CRC failed');r=json.loads(z.read('prepost-volume.json'))
  need(r['source_commit']==SOURCE_COMMIT and r['source_digest']==SOURCE_DIGEST,'source identity mismatch')
  d=out/'input';d.mkdir(parents=True,exist_ok=True)
  for n,h in r['files'].items():
   b=z.read(n);need(hashlib.sha256(b).hexdigest()==h,'pair member hash mismatch');(d/n).write_bytes(b)
 return plan,r
def worker(a):
 import cadquery as cq
 from OCP.BRepBndLib import BRepBndLib
 from OCP.Bnd import Bnd_Box
 plan,r=load_pair(a.pair,a.plan,a.out)
 pre=cq.Shape.importBrep(str(a.out/'input/six-before-export.brep'));post=cq.importers.importStep(str(a.out/'input/six-delivered.step')).val()
 for name,s in [('before',pre),('after',post)]:
  need(s.isValid() and len(s.Solids())==1,'native actual input invalid')
  bb=Bnd_Box();BRepBndLib.AddOptimal_s(s.wrapped,bb,False,False);actual=bb.Get()
  need(max(abs(x-y)for x,y in zip(actual,r[name]['bounds_mm']))<WITNESS_LIMIT,'source bounds differ')
 ia,ib=Intersector(pre),Intersector(post)
 meta=dict(scope='actual direct analytic face/ray/trim witnesses at failed source cavity X03Y08; finite sample only; original strict Boolean failure preserved',source_commit=SOURCE_COMMIT,source_digest=SOURCE_DIGEST,source_pair_sha256=PAIR_SHA,partition_plan_sha256=PLAN_SHA,source_files_sha256=r['files'],native_face_counts=[ia.map.Extent(),ib.map.Extent()],tolerances=dict(ray_intersector_mm=RAY_TOL,witness_limit_mm=WITNESS_LIMIT,native_material_gate_unchanged=True),expected_rays=len(make_rays(plan)),rows=[],faces_before=ia.faces,faces_after=ib.faces)
 for q in make_rays(plan):
  u=ia.ray(q['axis'],q['anchor'],*q['line'],q['window']);v=ib.ray(q['axis'],q['anchor'],*q['line'],q['window']);c=compare(u,v,q['window'])
  meta['rows'].append(dict(**q,before=u,after=v,comparison=c))
  write(a.out/'actual-ray-witnesses.json',meta)
  print(q['ray_id'],c['status'],c.get('max_interval_endpoint_delta_mm'),flush=True)
 counts={k:sum(x['comparison']['status']==k for x in meta['rows']) for k in sorted({x['comparison']['status'] for x in meta['rows']})}
 clear=[x for x in meta['rows'] if x['comparison']['status']=='witness_agrees']
 summary=dict(scope=meta['scope'],source_pair_sha256=PAIR_SHA,partition_plan_sha256=PLAN_SHA,expected_rays=meta['expected_rays'],audited_rays=len(meta['rows']),counts=counts,max_agree_endpoint_delta_mm=max([q['comparison']['max_interval_endpoint_delta_mm']for q in clear]or[0]),trim_inventory_changed_clear_rays=sum(x['comparison'].get('trim_inventory_signature_changed',False) for x in clear),native_face_counts=meta['native_face_counts'],sampled_face_signatures_before=len(ia.faces),sampled_face_signatures_after=len(ib.faces),finite_witness_complete=len(meta['rows'])==meta['expected_rays'],whole_material_accepted=False,original_strict_gate_failed=True,raw_triangle_independent_diagnostic='not run')
 write(a.out/'summary.json',summary);print(json.dumps(summary,indent=2),flush=True);return 0
def resource_limit():
 resource.setrlimit(resource.RLIMIT_AS,(3*1024**3,3*1024**3));resource.setrlimit(resource.RLIMIT_CPU,(75,80))
def main():
 p=argparse.ArgumentParser();p.add_argument('mode',choices=['run','worker']);p.add_argument('--pair',type=P,required=True);p.add_argument('--plan',type=P,required=True);p.add_argument('--out',type=P,required=True);a=p.parse_args()
 a.out=a.out.resolve();a.pair=a.pair.resolve();a.plan=a.plan.resolve()
 if a.mode=='worker':return worker(a)
 need(not a.out.exists(),'fresh witness output required');a.out.mkdir(parents=True)
 cmd=[sys.executable,'-B',str(P(__file__).resolve()),'worker','--pair',str(a.pair),'--plan',str(a.plan),'--out',str(a.out)]
 env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1')
 try:
  q=subprocess.run(cmd,preexec_fn=resource_limit,env=env,timeout=90,capture_output=True,text=True);(a.out/'process.log').write_text(q.stdout+q.stderr);print(q.stdout);return q.returncode
 except subprocess.TimeoutExpired:
  write(a.out/'bounded-failure.json',dict(status='timeout',scope='partial actual witness records only; original gate failed'));return 1
if __name__=='__main__':sys.exit(main())
