"""Append-only TMK identity registry over the existing catalog. No CAD or release."""
from pathlib import Path
from decimal import Decimal
import argparse,hashlib,json,re,subprocess,importlib.util,sys,os,fcntl,ast,math,struct,types
P=Path; V='cad/v22/'
BASE='bf9752d5bef156a7949d22b23ef2f683c586fcc8'
GENESIS_COUNT=168
GENESIS_HEAD='e68b3c83d00d8bbc07dcdaa93b8f3ebfa07ff2d2052039d087a92107948c396d'
CAT=V+'dec26-part-catalog-v1/catalog.json'
SUCCESSOR=V+'dec26-catalog-calibration-successor/catalog.json'
TOOLS=V+'dec26-part-catalog-v1/catalog_tools.py'
FIT=V+'dec26-catalog-traceability/traceability_report.py'
KNOWN={
 'TMK-9005 R01':(V+'dec26-tmk9005-tracked-label-repro/tracked_candidate.py',V+'dec26-tmk9005-tracked-label-repro/proof/audit.json'),
 'TMK-9005 R02':(V+'dec26-tmk9005-r02-9006-r04-tagless/compact.py',V+'dec26-tmk9005-r02-9006-r04-tagless/proof/TMK-9005-R02-audit.json'),
 'TMK-9006 R03':(V+'dec26-tmk9006-r03-measured6/source/v3_measured_candidate.py',V+'dec26-tmk9006-r03-measured6/proof/label-audit.json'),
 'TMK-9006 R04':(V+'dec26-tmk9005-r02-9006-r04-tagless/compact.py',V+'dec26-tmk9005-r02-9006-r04-tagless/proof/TMK-9006-R04-audit.json'),
 'TMK-9006 R05':(V+'dec26-tmk9006-r05-edge/edge_successor.py',V+'dec26-tmk9006-r05-edge/proof/TMK-9006-R05-audit.json')}
def need(x,m):
 if not x:raise ValueError(m)
def pairs(items):
 r={}
 for k,v in items:need(k not in r,'duplicate JSON key '+k);r[k]=v
 return r
def parse(b):return json.loads(b,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in()).throw(ValueError('nonfinite '+x)))
def canonical(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(v):return sha(canonical(v))
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def idkey(part,rev):
 need(isinstance(part,str)and re.fullmatch(r'TMK-\d{4}',part),'invalid part ID')
 need(isinstance(rev,str)and re.fullmatch(r'R\d{2}',rev)and rev!='R00','invalid revision')
 return part+' '+rev
def hash64(v):return isinstance(v,str)and re.fullmatch('[0-9a-f]{64}',v)is not None
def hash40(v):return isinstance(v,str)and re.fullmatch('[0-9a-f]{40}',v)is not None
def path_safe(p):
 p=P(p);need(not p.is_absolute()and p.parts and '..'not in p.parts,'unsafe source/artifact path');return p
class Source:
 def __init__(self,repo,root,ref=BASE):
  self.repo=P(repo).resolve();self.root=P(root).resolve();self.ref=self.git('rev-parse',ref+'^{commit}')
 def git(self,*a):return subprocess.check_output(['git','-C',str(self.repo),*a],text=True).strip()
 def read(self,path):
  p=(self.root/path_safe(path)).resolve();need(p.is_relative_to(self.root)and p.is_file(),'missing source '+path)
  b=p.read_bytes();h=self.git('rev-parse',self.ref+':'+path)
  need(blob(b)==h,'source blob mismatch '+path)
  return b,{'commit':self.ref,'path':path,'object_sha':h,'sha256':sha(b)}
 def attest(self,pin,*,feature=False):
  """Revalidate every future source or catalog pin against immutable Git bytes."""
  need(isinstance(pin,dict)and set(pin)=={'commit','path','object_sha','sha256'},'source pin requires exact commit/path/object/SHA256')
  need(hash40(pin['commit'])and hash40(pin['object_sha'])and hash64(pin['sha256']),'invalid source commit/object/SHA256')
  path=path_safe(pin['path']);need(path.as_posix().startswith(V)and not any(x.lower()in ('donor','reference','private','superseded')for x in path.parts),'prohibited source path')
  need(self.git('rev-parse',pin['commit']+'^{commit}')==pin['commit'],'source ref not exact commit')
  need(self.git('rev-parse',pin['commit']+':'+path.as_posix())==pin['object_sha'],'source Git object mismatch')
  q=(self.root/path).resolve()
  # Exact immutable object, not the current worktree when it differs.
  if q.is_relative_to(self.root)and q.is_file()and blob(q.read_bytes())==pin['object_sha']:b=q.read_bytes()
  else:b=subprocess.check_output(['git','-C',str(self.repo),'cat-file','blob',pin['object_sha']])
  need(blob(b)==pin['object_sha']and sha(b)==pin['sha256'],'source bytes SHA mismatch')
  if feature:feature_source(path,b)
  return b
 def immutable(self,path):
  rel=path_safe(path).as_posix();h=self.git('rev-parse',self.ref+':'+rel)
  need(hash40(h),'source object not a blob pin')
  q=(self.root/rel).resolve()
  if q.is_relative_to(self.root)and q.is_file()and blob(q.read_bytes())==h:b=q.read_bytes()
  else:b=subprocess.check_output(['git','-C',str(self.repo),'cat-file','blob',h])
  pin={'commit':self.ref,'path':rel,'object_sha':h,'sha256':sha(b)}
  self.attest(pin);return b,pin
 def module(self,path):
  b,pin=self.immutable(path);m=types.ModuleType('_registry_'+P(path).stem);m.__file__=str(self.root/path);exec(compile(b,str(self.root/path),'exec'),m.__dict__);return m
def event(prev,kind,data):
 e={'seq':0 if prev is None else prev['seq']+1,'previous_sha256':None if prev is None else prev['event_sha256'],'kind':kind,'data':data}
 return e|{'event_sha256':digest(e)}
def append(rows,kind,data):rows.append(event(rows[-1]if rows else None,kind,data))
def feature_source(path,b):
 """Conservative source-only qualification, NOT proof of native geometry.
 First policy accepts authored Python CAD feature modules only. Other languages
 or wrapper scripts need an explicit independently reviewed adapter.
 """
 need(path.as_posix().startswith((V+'dec25-swarm/',V+'dec25-rim-power/',V+'dec25-followup/',V+'dec26-')) and path.suffix=='.py'and not any(seg.lower().startswith(('catalog','test_','render','audit','validate'))for seg in path.parts[-1:]),'allocation requires allowlisted authored native CAD feature Python, not metadata/report/test')
 need(not re.search(r'(private|donor|personal|unpublished|restricted|superseded|reference)',path.as_posix(),re.I),'unapproved/private/reference feature path')
 need(not re.search(r'/(?:workspace|home/(?:waylon|agent))/|libfile_[0-9a-f]{32}|waylon[@]|api[_-]?key\s*=\s*["\x27]',b.decode('utf-8'),re.I),'feature source privacy screen failed')
 t=ast.parse(b.decode('utf-8'))
 imports=[]
 for n in ast.walk(t):
  if isinstance(n,ast.Import):imports.extend(x.name for x in n.names)
  elif isinstance(n,ast.ImportFrom)and n.module:imports.append(n.module)
 need(any(x.split('.')[0]in ('cadquery','OCP')for x in imports),'source has no native CAD import')
 geom={'Workplane','makeBox','makeCylinder','makeCone','makeLoft','makeTorus','makeSphere','makeFromWires','extrude','revolve','loft','sweep','cut','fuse','intersect','fillet','chamfer','BOPAlgo_BOP','BRepAlgoAPI_Cut'}
 need(any(isinstance(n,ast.Call)and ((isinstance(n.func,ast.Attribute)and n.func.attr in geom)or(isinstance(n.func,ast.Name)and n.func.id in geom))for n in ast.walk(t)),'source has no explicit native feature operation')
FIT_FIELDS=('fit_family','fit_profile','fit_display_profile','nominal_clearance_dimension','nominal_clearance_value','nominal_reference','signed_delta','signed_delta_unit','clearance_unit','fit_memberships')
def fit_record(r):
 return {k:r.get(k)for k in FIT_FIELDS}
def catalog_attestation(source,design):
 """At allocation the exact reviewed catalog already owns the part identity.
 A newer revision may be reserved before new build proof, but not new geometry
 identity or a new signed fit that the catalog does not yet define.
 """
 trusted=Source(source.repo,source.root,BASE);catalog=trusted.module(TOOLS);fit=trusted.module(FIT);chosen=None
 for path in (CAT,SUCCESSOR):
  b,pin=source.immutable(path);doc=catalog.validate(parse(b))
  _,row_errors,group_errors=fit.fit_contract(doc);need(not row_errors and not group_errors,'invalid signed fit catalog')
  matches=[r for r in doc['parts'] if r['part_number']==design['part_number']]
  need(len(matches)<=1,'duplicate catalog identity')
  if matches:chosen=(matches[0],pin)
 need(chosen is not None,'part ID unregistered in authoritative catalog')
 row,pin=chosen
 need(row['active']is True and row.get('release')is False,'inactive/released catalog allocation needs reviewed successor')
 need(all(row[k]==design[k]for k in ('geometry_key','variant','category')),'catalog design identity mismatch')
 need(fit_record(row)==design['fit'],'fit does not exactly match signed catalog membership')
 return {'catalog':pin,'row_sha256':digest(row),'catalog_revision':row['revision'],'catalog_source':row['source']}
def verify_future(d,source):
 need(set(d)=={'part_number','revision','geometry_key','variant','category','parameters','fit','source','parameters_sha256','catalog_attestation','historical_import','release'},'future revision schema')
 need(d['historical_import']is False and d['release']is False,'future historical/release prohibited')
 need(all(isinstance(d[k],str)and d[k].strip()for k in ('geometry_key','variant','category')),'empty design metadata')
 need(isinstance(d['parameters'],dict)and d['parameters']and hash64(d['parameters_sha256'])and d['parameters_sha256']==digest(d['parameters']),'new revision lacks exact immutable parameters')
 fit_code(d['fit']);source.attest(d['source'],feature=True)
 # Recompute catalog attestation at the feature source commit, not HEAD.
 cp=d['catalog_attestation'];need(isinstance(cp,dict)and set(cp)=={'catalog','row_sha256','catalog_revision','catalog_source'}and hash64(cp['row_sha256']),'malformed catalog attestation')
 need(cp['catalog']['commit']==d['source']['commit'],'catalog and feature commits differ')
 source.attest(cp['catalog'])
 at=Source(source.repo,source.root,d['source']['commit'])
 need(catalog_attestation(at,d)==cp,'stale/forged catalog registration')
def design(r,source,params,*,historical=False):
 return {'part_number':r['part_number'],'revision':r['revision'],'geometry_key':r.get('geometry_key'),'variant':r.get('variant'),'category':r.get('category'),'source':source,'parameters':params,'fit':fit_record(r),'historical_import':historical,'release':False}
def known_evidence(s,k):
 source,audit=KNOWN[k];sb,sp=s.read(source);ab,ap=s.read(audit);a=parse(ab)
 if 'revision'in a:need(idkey(a['part_number'],a['revision'])==k,'historical audit mismatched');lines=a['printed_lines'];files=a.get('files_sha256',a.get('native_file_sha256'));mark={'format':'historical_full_text','printed_lines':lines,'placement':a['placement'],'font':a['font']}
 else:
  need(a['part_number']==k.replace(' ','-'),'historic compact audit mismatch');lines=a['lines'];files=a['file_sha256']
  mark={'format':'historical_native_monoline','printed_lines':lines,'glyph_mm':a['glyph_mm'],'gap_mm':a['text_gap_mm'],'depth_mm':a['engraving_depth_mm'],'font':'native primitive strokes, not TTF','placement':{'tool_bounds':a['tool_bounds'],'tag':a['tag'],'print_orientation':'bed down as documented; exact print matrix not present in compact audit'},'fit_nominal_mm':a['fit_nominal_mm'],'fit_basis':a['fit_basis']}
 raw=a.get('raw',a.get('direct_raw'));need(raw.get('pass')is True,'historical raw failure')
 need(isinstance(files,dict)and len(files)==2 and all(re.fullmatch('[0-9a-f]{64}',x)for x in files.values()),'missing historic native hashes')
 return {'identity':k,'source':sp,'audit':ap,'mark':mark,'artifact_sha256s':files,'raw':raw,'scope':'historical native engineering evidence; source audit pinned, native bytes not rechecked here','physical_status':'pending','current_build':False,'release':False}
def bootstrap(s):
 """Deterministic existing catalog import; no invented geometry or unseen revision."""
 need(s.ref==BASE,'bootstrap source revision must match historical migration pin')
 base,basepin=s.read(CAT);succ,succpin=s.read(SUCCESSOR);doc=parse(base);new=parse(succ)
 catalog=s.module(TOOLS);fit=s.module(FIT)
 catalog.validate(doc);catalog.validate(new)
 for x in (doc,new):
  _,rowerr,gerr=fit.fit_contract(x);need(not rowerr and not gerr,'signed fit catalog validation failed')
 rows=[];append(rows,'genesis',{'catalog':basepin,'successor_catalog':succpin,'scope':'existing catalog IDs + specifically corroborated source native histories; not complete historical print inventory','release':False})
 by={idkey(r['part_number'],r['revision']):r for r in doc['parts']}
 for k,r in sorted(by.items()):
  append(rows,'reserve_revision',design(r,r['source'],{'state':'historical unknown exact parameters; use original pinned catalog/source, never assume identical rebuilt geometry'},historical=True)|{'catalog_active':r['active'],'catalog_label_status':r['label']['status']})
 # Known historical source evidence is separate from assigned identity.
 ev={k:known_evidence(s,k)for k in KNOWN}
 append(rows,'historical_build',ev['TMK-9005 R01'])
 successor={r['part_number']:r for r in new['parts']}
 for k in ('TMK-9005 R02','TMK-9006 R03','TMK-9006 R04','TMK-9006 R05'):
  part,rev=k.split();r=successor[part]
  selected=r if r['revision']==rev else next(x for x in r.get('revision_history',[])+r.get('revision_candidates',[])if x['revision']==rev)
  e=ev[k];ss=selected['source_successor'];need(ss['path']==e['source']['path']and ss['sha256']==e['source']['sha256'],'catalog successor source SHA mismatch')
  evidence=selected.get('historical_native_proof',selected.get('evidence'));need(evidence['audit']['sha256']==e['audit']['sha256']and evidence['native_file_sha256']==e['artifact_sha256s'],'catalog successor audit pin mismatch')
  # Use original controlling part identity/fit family; evidence supports later
  # design and actual marker only. R03/R05 share current side fit memberships.
  r=dict(r,revision=rev);append(rows,'reserve_revision',design(r,e['source'],{'state':'historical engineering source; no full parameter closure asserted','source_audit_sha256':e['audit']['sha256']},historical=True)|{'catalog_active':selected.get('active',rev==successor[part]['revision']),'catalog_label_status':'historical_native_geometry'})
  append(rows,'historical_build',e)
 for r in sorted(new.get('reserved_provisional_ids',[]),key=lambda x:x['part_number']):
  append(rows,'reserve_id',{'part_number':r['part_number'],'revision':r['revision'],'reason':r['role_assignment'],'source_successor':r['source_successor'],'release':False})
 # Catalog marks the fixture as outside product register; explicit known identity
 # reservation prevents accidental assignment, without claiming full fixture proof.
 append(rows,'reserve_id',{'part_number':'TMK-9090','revision':'R01','reason':'existing generic native-label calibration fixture outside active product catalog; do not reuse','release':False})
 verify(rows,rows,source=s,expected_head=rows[-1]['event_sha256'])
 return rows
def verify(rows,genesis_prefix,*,source,expected_head):
 need(isinstance(genesis_prefix,list)and len(genesis_prefix)==GENESIS_COUNT and genesis_prefix[-1].get('event_sha256')==GENESIS_HEAD,'explicit immutable historical genesis pin required')
 need(hash64(expected_head) and bool(rows) and rows[-1].get('event_sha256')==expected_head,'required reviewed ledger head mismatch')
 need(rows[:len(genesis_prefix)]==genesis_prefix,'historical genesis prefix changed')
 state={};ids={};reserved={};builds=set();prev=None
 for e in rows:
  need(set(e)=={'seq','previous_sha256','kind','data','event_sha256'}and type(e['seq'])is int,'wrong event fields')
  need(e==event(prev,e['kind'],e['data']),'append-only event hash chain broken')
  kind,d=e['kind'],e['data'];need(d.get('release')is False,'registry cannot release; use actual catalog release gate')
  if prev is None:need(kind=='genesis','missing genesis')
  elif kind=='genesis':raise ValueError('duplicate genesis')
  elif kind in ('reserve_revision','reserve_id'):
   future=e['seq']>=len(genesis_prefix)
   if future:
    need(d.get('historical_import') is not True,'cannot fabricate new historical revision')
    need(kind=='reserve_revision','new reserve-only IDs require reviewed policy migration')
    verify_future(d,source)
   p,r=d['part_number'],d['revision'];k=idkey(p,r);rv=int(r[1:]);need(k not in state and p not in reserved,'reused identity')
   if kind=='reserve_id':need(p not in ids and rv==1,'cannot reserve assigned ID/non-R01');reserved[p]=rv
   else:
    need(isinstance(d.get('geometry_key'),str)and d['geometry_key'],'missing geometry identity')
    if p in ids:
     old=state[ids[p]];need(d['geometry_key']==old['geometry_key'],'part ID reused for another geometry')
     need(d['fit']==old['fit'],'fit change needs separate part ID; no reinterpretation')
     # Historic gaps are observed high-water values, not invented records.
     need(rv>int(old['revision'][1:]) and (d.get('historical_import')is True or rv==int(old['revision'][1:])+1),'revision must advance exactly one for new work')
    else:
     need(rv==1 or d.get('historical_import')is True,'new ID starts R01')
     if future:
      c=d['catalog_attestation'];need(c['catalog_revision']==r and c['catalog_source']['path']==d['source']['path']and c['catalog_source']['object_sha']==d['source']['object_sha'],'new ID must bind exact active catalog R01 native source')
     need(not any(v.get('geometry_key')==d['geometry_key']for v in state.values()),'geometry key already assigned')
    if not d.get('historical_import'):need(future,'nonhistorical event inside fixed genesis')
    ids[p]=k
   state[k]=d
  elif kind in ('historical_build','build'):
   k=d['identity'];need(k in state and state[k].get('geometry_key'),'unknown/reserved build identity')
   if kind=='historical_build':
    need(genesis_prefix is None or e['seq']<len(genesis_prefix),'cannot append unaudited historical build')
    need(d.get('current_build')is False,'historical evidence cannot claim current build')
   else:raise ValueError('current build admission disabled pending actual producer/render integration; cannot admit caller Boolean')
  else:raise ValueError('unknown event kind '+kind)
  prev=e
 return {'revisions':state,'current_reservations':ids,'reserved_ids':reserved,'next_revision':{p:'R'+str(int(k[-2:])+1).zfill(2)for p,k in ids.items()if int(k[-2:])<99}}
def fit_code(fit):
 """Compact code only from exact signed-fit dimension, never a pilot diameter."""
 need(isinstance(fit,dict)and set(fit)==set(FIT_FIELDS),'fit must use exact typed catalog fields')
 mode=fit['fit_profile'];need(mode is None or mode in ('standard','tight','loose','shared','tuning'),'unknown fit profile')
 memberships=fit['fit_memberships']
 if mode is None:
  need(all(fit[k] is None for k in FIT_FIELDS if k!='fit_memberships')and memberships in (None,[]),'nonfit requires explicit null fit fields');return ()
 need(isinstance(memberships,list)and bool(memberships)and all(isinstance(x,dict)for x in memberships),'missing fit memberships')
 if mode=='shared':
  need(len(memberships)>1 and fit['fit_display_profile']=='COMMON'and all(fit[k]is None for k in ('nominal_clearance_value','nominal_reference','signed_delta','signed_delta_unit','clearance_unit')),'invalid shared fit');return ('COMMON',)
 need(len(memberships)==1 and memberships[0].get('fit_profile')==mode,'single fit membership profile mismatch')
 need(all(type(x)in(int,float)and math.isfinite(x)for x in (fit['nominal_clearance_value'],fit['signed_delta'],fit['nominal_reference']['value'])),'fit numeric fields required')
 need(all(fit[k]==memberships[0].get(k)for k in ('fit_family','fit_profile','fit_display_profile','nominal_clearance_dimension','nominal_clearance_value','nominal_reference','signed_delta','signed_delta_unit')),'signed membership metadata mismatch')
 n=fit['nominal_reference'];need(n['unit']=='mm'and fit['signed_delta_unit']=='mm','fit unit mismatch')
 a=Decimal(str(fit['nominal_clearance_value']));v=Decimal(str(n['value']));d=Decimal(str(fit['signed_delta']));need(a==v+d and a>=0 and v>=0,'absolute fit differs from nominal+delta')
 need((mode in ('standard','tuning')and d==0)or(mode=='tight'and d<0)or(mode=='loose'and d>0),'fit profile sign disagrees with delta')
 def cents(x):q=x*100;need(q==q.to_integral_value()and abs(q)<=999,'fit code needs explicit larger/precision label');return str(int(abs(q)))
 if mode=='tuning':
  # A tuning specimen shares receiving clearance; stock dimension is separate.
  memberships=fit.get('fit_memberships') or [];t=next((m.get('tuning_stock')for m in memberships if m.get('fit_profile')=='tuning'),None)
  need(t and t['unit']=='mm'and t['dimension']!=n['dimension'],'tuning stock dimension missing')
  return ('N'+cents(v),'S+'+cents(Decimal(str(t['value']))))
 if d==0:return ('N'+cents(v),)
 need((mode=='tight'and d<0)or(mode=='loose'and d>0),'fit profile sign')
 return (('+'if d>0 else '-')+cents(d),'A'+cents(a))
def mark_and_filename(d):
 """Prospective compact marking requirement, not generated or qualified CAD."""
 k=idkey(d['part_number'],d['revision']);codes=fit_code(d['fit'])
 stem=k.replace(' ','-')+('' if not codes else '-'+'-'.join(c.replace('+','P').replace('-','M')for c in codes))
 return {'identity':k,'engrave_lines_full':[d['part_number'],d['revision'],*codes],'engrave_lines_compact_candidate':[d['part_number'][4:],d['revision'],*codes],'file_stem':stem,'scope':'planned mark; full helper already supported, compact historical format preserved but new compact build admission requires dedicated equivalent native guard; no tag by default'}
def check_chain_file(path,source,expected_head):
 seed=bootstrap(source);rows=[parse(line)for line in P(path).read_bytes().splitlines() if line];return rows,verify(rows,seed,source=source,expected_head=expected_head)
def allocate(path,seed,expected_head,spec,source):
 """Cooperating local writer CAS under file lock, not crash atomic."""
 need(isinstance(spec,dict)and set(spec)=={'part_number','revision','geometry_key','variant','category','source_path','parameters','fit'},'allocation spec fields')
 need(isinstance(spec['parameters'],dict)and bool(spec['parameters']),'explicit parameters required')
 need(isinstance(spec['fit'],dict),'explicit fit contract required')
 need(spec['source_path'].startswith(V)and not any(x.lower()in ('donor','reference','private','superseded')for x in path_safe(spec['source_path']).parts),'allocation source must be public native CAD')
 b,src=source.immutable(spec['source_path']);feature_source(P(spec['source_path']),b)
 d={k:spec[k]for k in ('part_number','revision','geometry_key','variant','category','parameters','fit')}
 d.update(source=src,parameters_sha256=digest(spec['parameters']),historical_import=False,release=False)
 d['catalog_attestation']=catalog_attestation(source,d)
 # Verify signed code before appending (no silently invented clearance).
 fit_code(d['fit'])
 with P(path).open('r+b')as f:
  fcntl.flock(f,fcntl.LOCK_EX)
  rows=[parse(line)for line in f.read().splitlines()if line]
  need(hash64(expected_head)and rows[-1]['event_sha256']==expected_head,'stale ledger head; re-read registry')
  verify(rows,seed,source=source,expected_head=expected_head)
  append(rows,'reserve_revision',d);verify(rows,seed,source=source,expected_head=rows[-1]['event_sha256'])
  f.seek(0,os.SEEK_END);f.write(canonical(rows[-1])+b'\n');f.flush();os.fsync(f.fileno())
 return rows[-1]
def artifact_contract(state,identity,manifest,root):
 """Structural preflight for export evidence. NOT native admission or release.
 Existing native producer+independent gates must run separately; this function
 refuses unsupported/unmarked exports before any native work.
 """
 need(identity in state['revisions'],'unknown identity')
 d=state['revisions'][identity];need(d.get('geometry_key') and d.get('historical_import') is False,'historical/reserved identity cannot create current build')
 need(set(manifest)=={'identity','design_sha256','build_id','disposition','release','artifacts','label_audit','source','parameters_sha256','render_receipt'},'artifact manifest field mismatch')
 need(manifest['identity']==identity and manifest['design_sha256']==digest(d)and manifest['source']==d['source'] and manifest['parameters_sha256']==d['parameters_sha256'],'stale revision/source/parameter binding')
 need(manifest['disposition']=='engineering_marked_only'and manifest['release']is False,'unmarked/experimental cannot be printable release')
 need(re.fullmatch('[0-9a-f]{64}',manifest['build_id'])is not None,'build ID must be explicit unique digest')
 root=P(root);need(not root.is_symlink(),'symlink artifact root');root=root.resolve();stem=mark_and_filename(d)['file_stem'];arts=manifest['artifacts'];need(set(arts)=={'step','stl','render'},'exact STEP/STL/render evidence required')
 out={};inodes=set()
 def checked_artifact(desc):
  need(isinstance(desc,dict)and set(desc)=={'path','sha256'}and hash64(desc['sha256']),'artifact descriptor invalid')
  rel=path_safe(desc['path']);q=root
  for seg in rel.parts:
   q=q/seg;need(not q.is_symlink(),'symlink artifact path')
  p=q.resolve();need(p.is_relative_to(root)and p.is_file(),'artifact missing/outside')
  st=p.stat();inode=(st.st_dev,st.st_ino);need(st.st_nlink==1 and inode not in inodes,'hardlink or aliased artifact role');inodes.add(inode)
  need(sha(p.read_bytes())==desc['sha256'],'artifact byte hash mismatch');return p
 def format_check(p,role):
  with p.open('rb')as f:head=f.read(84)
  if role=='step':
   need(head.startswith(b'ISO-10303-21;'),'STEP exchange header invalid')
   with p.open('rb')as f:f.seek(max(0,p.stat().st_size-100));need(b'END-ISO-10303-21;'in f.read(),'STEP exchange trailer invalid')
  elif role=='stl':
   need(len(head)==84,'raw STL header invalid');n=struct.unpack('<I',head[80:84])[0];need(n>0 and p.stat().st_size==84+50*n,'raw binary STL size/count invalid')
  else:
   need(len(head)>=24 and head[:8]==b'\x89PNG\r\n\x1a\n'and head[12:16]==b'IHDR'and all(x>0 for x in struct.unpack('>II',head[16:24])),'PNG header invalid')
 for kind,desc in arts.items():
  ext={'step':'.step','stl':'.stl','render':'.png'}[kind]
  need(set(desc)=={'path','sha256'}and P(desc['path']).name==stem+ext,'artifact filename does not bind exact part/revision/fit')
  p=checked_artifact(desc);format_check(p,kind);out[kind]=p
 rr=manifest['render_receipt'];need(set(rr)=={'identity','build_id','rendered_this_build','render_input_sha256','render_sha256'}and rr['identity']==identity and rr['build_id']==manifest['build_id']and rr['rendered_this_build']is True and rr['render_input_sha256']==arts['stl']['sha256']and rr['render_sha256']==arts['render']['sha256'],'stale or substituted render receipt')
 ad=manifest['label_audit'];need(set(ad)=={'path','sha256'},'label audit descriptor')
 p=checked_artifact(ad)
 audit=parse(p.read_bytes());need(audit.get('part_number')==d['part_number']and audit.get('revision')==d['revision'],'native label audit ID/revision mismatch')
 need(audit.get('canonical_text')==identity and audit.get('status')=='native_verified','existing full helper native verification required; compact historical/alternate unsupported')
 # Existing producer label_gate will separately check font/placement/raw,
 # directed material, safe region and exact files; no claims on strings alone.
 return {'identity':identity,'paths':out,'audit_path':p,'state':'structural_preflight_only','native_admission':False,'release':False}
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--repo',required=True,type=P);a.add_argument('--source-root',required=True,type=P);g=a.add_mutually_exclusive_group(required=True);g.add_argument('--bootstrap',type=P);g.add_argument('--verify',type=P);g.add_argument('--allocate',type=P);a.add_argument('--spec',type=P);a.add_argument('--expected-head');a.add_argument('--new-source-ref');u=a.parse_args();s=Source(u.repo,u.source_root)
 if u.bootstrap:
  rows=bootstrap(s)
  with u.bootstrap.open('xb')as f:
   for e in rows:f.write(canonical(e)+b'\n')
  v=verify(rows,rows,source=s,expected_head=rows[-1]['event_sha256'])
 elif u.allocate:
  need(u.spec and u.expected_head and u.new_source_ref,'allocation requires explicit spec, reviewed ledger head and new exact Git ref')
  entry=allocate(u.allocate,bootstrap(s),u.expected_head,parse(u.spec.read_bytes()),Source(u.repo,u.source_root,u.new_source_ref))
  rows,v=check_chain_file(u.allocate,s,entry['event_sha256'])
 else:
  need(u.expected_head,'verify requires reviewed expected head pin')
  rows,v=check_chain_file(u.verify,s,u.expected_head)
 print(json.dumps({'events':len(rows),'head_sha256':rows[-1]['event_sha256'],'revision_count':len(v['revisions']),'known_next':{k:v['next_revision'][k]for k in ('TMK-9005','TMK-9006')},'reserved_ids':v['reserved_ids'],'release':False},indent=2))
if __name__=='__main__':main()
