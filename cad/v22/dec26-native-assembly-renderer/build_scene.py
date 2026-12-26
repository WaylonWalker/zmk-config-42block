'''Strict independently pinned native source assembly scene builder.
No rendering substitution, no private donor geometry, no automatic source refresh. All dimensions mm.'''
import argparse,json,hashlib,struct,math,os
from pathlib import Path
from collections import defaultdict
R=Path(__file__).resolve().parents[2];H=Path(__file__).resolve().parent

def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for x in iter(lambda:f.read(2**20),b''):h.update(x)
 return h.hexdigest()

def source(root,e):
 path=e['path'];p=(root/path).resolve()
 if root not in p.parents:raise ValueError('source outside approved root: '+path)
 parts=Path(path).parts
 if any(x.lower() in ('private','superseded','donor','reference') or x.lower().startswith('private-') or x.lower().startswith('original-keyboard') for x in parts):raise ValueError('private/donor/obsolete source prohibited: '+path)
 if e.get('missing') or not p.is_file():raise FileNotFoundError('approved source missing: '+path)
 if p.stat().st_size!=e['bytes'] or digest(p)!=e['sha256']:raise ValueError('source changed/obsolete; review registry before updating pins: '+path)
 return p

def stl_check(p):
 import numpy as np
 with p.open('rb') as f:
  header=f.read(84)
  if len(header)!=84:raise ValueError('invalid STL: '+str(p))
  n=struct.unpack('<I',header[80:84])[0]
 if n<1 or p.stat().st_size!=84+n*50:raise ValueError('binary STL required; no repair or replacement: '+str(p))
 dtype=np.dtype([('normal','<f4',3),('xyz','<f4',(3,3)),('attr','<u2')]);a=np.memmap(p,offset=84,mode='r',dtype=dtype,shape=(n,));lo=np.full(3,np.inf);hi=-lo;deg=0
 for j in range(0,n,100000):
  q=np.asarray(a[j:j+100000]['xyz'],dtype=np.float64)
  if not np.isfinite(q).all():raise ValueError('nonfinite native mesh: '+str(p))
  lo=np.minimum(lo,q.min(axis=(0,1)));hi=np.maximum(hi,q.max(axis=(0,1)));deg+=int(np.count_nonzero(np.linalg.norm(np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]),axis=1)==0))
 if any(x<=0 for x in hi-lo):raise ValueError('degenerate extent: '+str(p))
 # No mesh repair. Degenerate facets rejected for render admission; topology certification remains supplied native evidence.
 if deg:raise ValueError(f'raw exported zero-area facets {deg}; source needs new native tessellation audit, not repair: {p}')
 return {'triangles':int(n),'bbox_mm':[lo.tolist(),hi.tolist()],'zero_area_triangles':deg,'mesh_sha256':digest(p)}

def mesh(root,entry,cache):
 if entry['status'] in ('superseded','pending','obsolete','missing'):raise ValueError('unrenderable asset status '+entry['id']+': '+entry['status'])
 p=source(root,entry['source']);[source(root,e) for e in entry['evidence']]
 if p.suffix.lower()=='.step':
  import cadquery as cq
  dst=cache/(entry['id']+'-'+entry['source']['sha256'][:16]+'.stl');cache.mkdir(exist_ok=True,parents=True)
  meta=dst.with_suffix('.mesh.json')
  if dst.exists():
   if not meta.is_file():raise ValueError('unproven generated mesh cache; delete cache explicitly and regenerate: '+str(dst))
   m=json.loads(meta.read_text())
   if m['source_sha256']!=entry['source']['sha256'] or m['mesh_sha256']!=digest(dst) or m['deflection_mm']!=.045 or m['angular_tolerance_rad']!=.14:raise ValueError('generated native mesh cache changed, reject: '+str(dst))
  else:
   s=cq.importers.importStep(str(p)).val()
   if not s.isValid() or not len(s.Solids()):raise ValueError('invalid source-native STEP: '+entry['id'])
   tmp=dst.with_suffix('.tmp.stl');cq.exporters.export(s,str(tmp),tolerance=.045,angularTolerance=.14);check=stl_check(tmp);os.replace(tmp,dst);meta.write_text(json.dumps(dict(source_sha256=entry['source']['sha256'],mesh_sha256=check['mesh_sha256'],deflection_mm=.045,angular_tolerance_rad=.14)))
 else:
  if p.suffix.lower()!='.stl':raise ValueError('unsupported source format '+str(p))
  dst=p
 check=stl_check(dst);return dst,check

def main(argv=None):
 a=argparse.ArgumentParser();a.add_argument('--root',type=Path,default=R);a.add_argument('--catalog',type=Path,default=H/'catalog.json');a.add_argument('--out',type=Path,required=True);a.add_argument('--mode',choices=('gallery','layout-review','assembly-review','assembly-ready'),required=True);a.add_argument('--variant');a.add_argument('--component',action='append',default=[]);a.add_argument('--explode',type=float,default=1.0);a.add_argument('--cap-z-mm',type=float,default=None);a.add_argument('--include-switches-sockets',action='store_true');a.add_argument('--camera',choices=('iso','top','underside','front'),default='iso');a.add_argument('--split-spacing',type=float,default=0);a.add_argument('--split-yaw',type=float,default=0);args=a.parse_args(argv)
 root=args.root.resolve();catalog=json.loads(args.catalog.read_text());out=args.out.resolve();out.mkdir(exist_ok=True,parents=True);cache=out/'mesh-cache';assets=catalog['assets'];mesh_cache={};instances=[];errors=[]
 def admit(id,variant=None):
  e=assets[id]
  if variant and variant not in e['allowed_variants'] and 'global' not in e['allowed_variants']:raise ValueError('variant mismatch: '+id+' is not registered to '+variant)
  if id not in mesh_cache:mesh_cache[id]=mesh(root,e,cache)
  return e,mesh_cache[id]
 def inst(id,t=(0,0,0),rot=(0,0,0),exp=(0,0,0),label=None,pose='native_world',variant=None):
  e,(p,info)=admit(id,variant)
  if e['frame']=='world' and pose not in ('native_world','gallery_centered'):raise ValueError('world source cannot use an unverified local mounting transform: '+id)
  if e['frame']=='local' and pose not in ('nominal_layout','provisional_mount','gallery_centered','native_local'):raise ValueError('local source needs explicit placement: '+id)
  if not all(math.isfinite(float(x)) for x in (*t,*rot,*exp)):raise ValueError('invalid transformation at '+id)
  instances.append({'id':id,'label':label or id,'role':e['role'],'source':e['source'],'evidence':e['evidence'],'mesh_file':str(p),'mesh_info':info,'scope':e['scope'],'status':e['status'],'frame':e['frame'],'pose_class':pose,'translation_mm':list(t),'rotation_xyz_deg':list(rot),'explode_mm':[float(x)*args.explode for x in exp],'rgb':e['rgb'],'material':e['material']})
 if args.mode=='gallery':
  if not args.component:raise ValueError('select one or more explicit gallery components; no omissions substituted')
  # Each gallery group geometry kept coherently together. Independently center each group for visual comparison only.
  groups=[]
  for name in args.component:
   if name not in catalog['gallery']:raise ValueError('unknown component '+name)
   g=catalog['gallery'][name]
   if not g.get('assets'):raise ValueError('missing component manifest '+name)
   b=[admit(id)[1][1]['bbox_mm'] for id in g['assets']];lo=[min(x[0][i] for x in b) for i in range(3)];hi=[max(x[1][i] for x in b) for i in range(3)];groups.append((name,g,lo,hi))
  # Unique non-overlapping gallery view, independent part assets retain native local relationships.
  scale=max(max(hi[i]-lo[i] for i in range(3)) for _,_,lo,hi in groups);pitch=max(8,scale*1.26);cols=min(3,len(groups));rows=math.ceil(len(groups)/cols)
  for j,(name,g,lo,hi) in enumerate(groups):
   x=(j%cols-(cols-1)/2)*pitch;y=((rows-1)/2-j//cols)*pitch
   t=(x-(lo[0]+hi[0])/2,y-(lo[1]+hi[1])/2,-lo[2])
   for id in g['assets']:inst(id,t,label=name+': '+id,pose='gallery_centered')
  scope='Independent actual source-native components arranged in a gallery for inspection. No mounting/assembly fit review.';missing=[];variant=None
 else:
  if args.variant not in catalog['variants']:raise ValueError('variant required: '+', '.join(catalog['variants']))
  variant=args.variant;v=catalog['variants'][variant];missing=v['release_missing'];scope=v['scope']
  if args.mode=='assembly-ready' and not v['assembly_release']:raise ValueError('assembly-ready denied: '+ '; '.join(missing))
  if not v['coherent_review_set']:raise ValueError('variant source stages are mixed/unintegrated; use independent gallery, no whole assembly allowed: '+scope)
  if args.mode in ('assembly-review','assembly-ready'):
   # Future coordinated assembly jobs must carry explicit complete reviewed asset placements; never infer from layout.
   placement_key='release_assembly_placements' if args.mode=='assembly-ready' else 'review_assembly_placements'
   placements=v.get(placement_key)
   if not placements:raise ValueError('actual reviewed assembly placements unavailable; use layout-review or gallery. Missing: '+'; '.join(missing))
   if args.mode=='assembly-ready':
    rel=v.get('release_evidence');rpt=json.loads(source(root,rel).read_text()) if rel else None
    if not rpt or rpt.get('variant')!=variant or rpt.get('native_assembly_geometry_verified') is not True:raise ValueError('no matching verified native assembly release evidence')
    required=set(v.get('release_required_roles',[]));found={assets[p['asset']]['role'] for p in placements}
    if not required or not required.issubset(found):raise ValueError('required release parts absent')
   for p in placements:
    e=assets[p['asset']];proof=json.loads(source(root,p['placement_evidence']).read_text());pose=p['pose_class']
    key=p['placement_id'];verified=proof.get('placements',{}).get(key)
    # Placement evidence must actually bind the exact variant, source BRep and transform, not just point to an unrelated audit.
    if proof.get('variant')!=variant or not verified or verified.get('asset')!=p['asset'] or verified.get('source_sha256')!=e['source']['sha256'] or verified.get('translation_mm')!=p['translation_mm'] or verified.get('rotation_xyz_deg')!=p['rotation_xyz_deg'] or verified.get('pose_class')!=pose:raise ValueError('mismatched or incomplete placement evidence: '+key)
    if e['frame']=='world' and any(abs(float(t))>1e-9 for t in (*p['translation_mm'],*p['rotation_xyz_deg'])):raise ValueError('source-native world asset changed physical pose: '+key)
    if args.mode=='assembly-ready' and verified.get('native_assembly_pose_verified') is not True:raise ValueError('unverified release pose: '+key)
    if pose not in ('native_world','native_local'):raise ValueError('unvalidated assembly pose rejected')
    if args.mode=='assembly-ready' and e['status']!='verified-assembly':raise ValueError('nonrelease source asset: '+p['asset'])
    inst(p['asset'],p['translation_mm'],p['rotation_xyz_deg'],p['explode_mm'],label=p.get('label'),pose=pose,variant=variant)
   scope+=' Explicit source-reviewed assembly poses only; renderer is not independent physical fit certification.'
  else:
   layout=json.loads(source(root,v['layout']).read_text())[v['layout_key']]
   # Native proof spec must bind the actual represented geometry to the exact chosen key coordinates and yaws.
   def kmap(s):return {(k['hand'],k['source_id']):k for k in s['keys']}
   wanted=kmap(layout);proof_bound=0
   for body in v['body_parts']:
    e=assets[body['asset']]
    if variant not in e['allowed_variants']:raise ValueError('variant mismatch: '+e['id']+' is not registered to '+variant)
    for pin in e['evidence']:
     if not pin['path'].endswith('/proof.json'):continue
     review=json.loads(source(root,pin).read_text());spec=review.get('spec')
     if not spec or 'keys' not in spec:continue
     prior=kmap(spec);assert set(prior)==set(wanted),('layout key set mismatch',variant)
     err=max(abs(wanted[k][p]-prior[k][p]) for k in wanted for p in ('x','y','rotation'))
     if err>1e-8:raise ValueError('layout proof pose mismatch '+variant+': '+str(err))
     proof_bound+=1
   if not proof_bound:raise ValueError('no native body layout proof evidence binds key poses: '+variant)
   # Rigid desk transform for standalone halves only. Preserve each half's geometry and key relative positions.
   split=variant.startswith('split')
   if (args.split_spacing or args.split_yaw) and not split:raise ValueError('desk arrangement only for independent split')
   def desk(hand,p):
    if not split:return p,0
    sign=1 if hand=='right' else -1;anchor=sign*70.;ang=math.radians(sign*args.split_yaw);x,y,z=p;return (anchor+(x-anchor)*math.cos(ang)-y*math.sin(ang)+sign*args.split_spacing/2,(x-anchor)*math.sin(ang)+y*math.cos(ang),z),sign*args.split_yaw
   for body in v['body_parts']:
    hand=body['hand'];t,r=desk(hand,(0,0,0));inst(body['asset'],t,(0,0,r),body['explode_mm'],pose='native_world',variant=variant)
   # Actual native caps at exact source XY/yaw, explicit provisional height and exploded for stock/representative proof.
   if args.cap_z_mm is None:raise ValueError('explicit --cap-z-mm required: current native cap physical installed datum not confirmed')
   if args.explode<.2:raise ValueError('layout review needs sufficient visible explosion; cannot claim actual placement on stock/representative body')
   for k in layout['keys']:
    hand=k['hand'];sign=1 if hand=='right' else -1;t,r=desk(hand,(k['x'],k['y'],args.cap_z_mm));inst('cap-'+k['profile'],t,(0,0,k['rotation']+r),(sign*25,0,60),label=hand+' '+k['source_id']+' '+k['profile']+' cap',pose='nominal_layout',variant=variant)
    if args.include_switches_sockets:
     # explicitly show native positive review hardware in a separate exploded layer, NOT physical placement certification.
     for g,z,e in [('akko-v3',0,25),('socket-v2',1.52,-30)]:
      t,r=desk(hand,(k['x'],k['y'],z))
      for id in catalog['gallery'][g]['assets']:inst(id,t,(0,0,k['rotation']+r),(sign*25,0,e),label=hand+' '+k['source_id']+' '+id,pose='provisional_mount',variant=variant)
   scope+=' Native caps shown exploded at exact source XY/yaw and explicitly provisional Z; no assembled fit.'
   if args.include_switches_sockets:scope+=' Actual native positive Akko and socket groups shown at unverified nominal pose, conflicts known in original/native case.'
 scene={'schema_version':1,'mode':args.mode,'variant':variant,'scope':scope,'assembly_fit_certified':False,'native_assembly_geometry_verified_by_source_release':args.mode=='assembly-ready','release_missing':missing,'camera':args.camera,'source_root':str(root),'catalog_sha256':digest(args.catalog.resolve()),'actual_asset_count':len(instances),'instance_count':len(instances),'unique_mesh_count':len(mesh_cache),'triangles_instances':sum(x['mesh_info']['triangles'] for x in instances),'instances':instances,'warnings':['Actual native source CAD tessellation; no donor geometry or synthetic placeholders.','Exploded display is visualization only; provisional poses explicitly classified.'],'registry':str(args.catalog.resolve())}
 (out/'scene.json').write_text(json.dumps(scene,indent=2)+'\n');print(json.dumps({k:scene[k] for k in ('mode','variant','scope','assembly_fit_certified','instance_count','unique_mesh_count','triangles_instances')},indent=2))
 if missing:print('RELEASE BLOCKED:', '; '.join(missing))
if __name__=='__main__':
 try:main()
 except Exception as e:raise SystemExit('REJECTED: '+str(e))
