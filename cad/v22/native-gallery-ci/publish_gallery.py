"""Validate successful actual CAD outputs; update generated PNG-only gallery tree.
No GitHub writes here. Workflow publishes the tree only after this passes.
"""
from pathlib import Path
from variants import VARIANTS,FULL_NATIVE_VARIANTS,variant_for_manifest,artifact_name_for
# A requested family entry without executable source proof is text-only.
PENDING_NATIVE={"macro15":"Macro15 (3 × 5)","macro9":"Macro9 (3 × 3)"}
import argparse,hashlib,json,math,re,shutil,zipfile,importlib.util,textwrap
from datetime import datetime,timezone
from PIL import Image,ImageDraw,ImageFont

def read(p):return json.loads(p.read_text())
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def sha_ok(s):return isinstance(s,str) and bool(re.fullmatch('[0-9a-f]{40}',s))
def checked(p,metadata):
 if not p.is_file() or p.stat().st_size!=metadata['bytes'] or digest(p)!=metadata['sha256'] or p.name!=metadata['name']:raise ValueError('missing or mismatched '+str(p.name))
def valid_manifest(m,expected_sha=None,expected_run=None):
 name=m.get('variant');v=variant_for_manifest(name,m.get('scope'))
 if not v or not sha_ok(m.get('source_sha')) or not str(m.get('run_id','')).isdigit():raise ValueError('invalid variant/source')
 if expected_sha and m['source_sha']!=expected_sha:raise ValueError('source SHA mismatch')
 if expected_run and m['run_id']!=expected_run:raise ValueError('source run mismatch')
 if m.get('schema')!=1 or m.get('scope')!=v.scope or m.get('key_count')!=v.keys or m.get('lower_cuts')!=v.lower_cuts or m.get('caption')!=v.caption or m.get('title')!=v.title or m.get('size')!=v.size or m.get('artifact_name')!=artifact_name_for(name,v.scope):raise ValueError('wrong geometry scope')
 # Legacy manifests omitted these fields; omission is unverified, never eligible.
 for k in ('print_eligible','native_label_verified'):
  if k in m and m[k] is not False:raise ValueError('engineering preview cannot assert '+k)
 if not all(m.get(k) is True for k in ('source_only','raw_topology_pass','engineering_preview_only')) or set(m.get('meshes',{}))!=set(v.parts) or set(m.get('images',{}))!={'top','bottom','iso'}:raise ValueError('incomplete geometry or proof')
 for h,d in m['meshes'].items():
  if not isinstance(d['triangles'],int) or d['triangles']<=0:raise ValueError('invalid triangle count')
  stem=h+'-full-lower' if v.scope=='full-lower' else h+'-representative' if h!='center' else 'center-unpopulated-stock'
  if d['mesh']['name']!=stem+'.stl' or d['step']['name']!=stem+'.step' or d['audit']['name']!=h+'-raw.json':raise ValueError('wrong role/file scope')
 expected_inputs=[m['meshes'][h]['mesh']['name'] for h in v.parts]+(['power-holder-installed.stl','power-grip-installed.stl'] if name=='joined42' else [])
 if [q.get('name') for q in m.get('render_inputs',[])]!=expected_inputs:raise ValueError('wrong native render inputs')
 expected=f'portajohn-{name}-{v.scope}-{m["source_sha"][:12]}-engineering-proof.zip'
 if m['archive']['name']!=expected:raise ValueError('wrong proof archive scope')
 if v.scope=='full-lower' and name in FULL_NATIVE_VARIANTS:
  q=m.get('full_native_proof',{});h=q.get('source_digest');
  if not isinstance(h,str) or not re.fullmatch('[0-9a-f]{64}',h) or set(q.get('component_proofs',{}))!=set(v.parts) or not q.get('prepared_manifest'):raise ValueError('missing full native component proof records')
 return v

def validate_images(p,m):
 for key,d in m['images'].items():
  f=p/(key+'.png');checked(f,d)
  with Image.open(f) as im:
   if im.format!='PNG' or im.width<600 or im.height<300:raise ValueError('bad render image')
   im.verify()

def audit_actual_raw(p):
 src=Path(__file__).resolve().parent.parent/'native-proof-ci/raw_audit.py'
 spec=importlib.util.spec_from_file_location('gallery_raw_audit',src);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m.audit(p)

def validate_artifact(p,sha,run):
 m=read(p/'manifest.json');v=valid_manifest(m,sha,run);validate_images(p,m)
 for h,d in m['meshes'].items():
  for key in ('mesh','step','audit'):checked(p/d[key]['name'],d[key])
  r=read(p/d['audit']['name']);keys=('duplicate','degenerate','boundary','nonmanifold','winding_conflicts')
  if r.get('topology_pass') is not True or r.get('triangles')!=d['triangles'] or any(r.get(k)!=0 for k in keys) or r.get('components')!=1 or not r.get('signed_volume_mm3',0)>0:raise ValueError('bad raw topology evidence')
  actual=audit_actual_raw(p/d['mesh']['name'])
  if not actual['topology_pass'] or actual['triangles']!=d['triangles'] or any(actual[k]!=r[k] for k in (*keys,'components','vertices','triangles')):raise ValueError('actual STL topology differs from reported gate')
 for d in m['render_inputs']:checked(p/d['name'],d)
 if m.get('variant') in FULL_NATIVE_VARIANTS and m['scope']=='full-lower':
  q=m['full_native_proof'];prep=q['prepared_manifest'];checked(p/prep['name'],prep);source=read(p/prep['name'])
  if source.get('source_only') is not True or source.get('source_commit')!=sha or source.get('source_digest')!=q['source_digest'] or source.get('variant')!=v.preset or source.get('status')!='prepared':raise ValueError('invalid source native full preparation proof')
  from build_full_native_gallery import source_digest
  src=Path(__file__).resolve().parent.parent/v.source
  if not src.is_dir() or source_digest(src)!=q['source_digest']:raise ValueError('actual current checkout source digest mismatch')
  for h,proof in q['component_proofs'].items():
   checked(p/proof['name'],proof);z=read(p/proof['name'])
   if z.get('source_only') is not True or z.get('source_commit')!=sha or z.get('source_digest')!=q['source_digest'] or z.get('source_prepare_manifest_sha256')!=prep['sha256'] or z.get('part')!=h or z.get('variant')!=v.preset or z.get('status')!='native engineering proof exact raw topology pass' or z.get('mesh_sha256')!=m['meshes'][h]['mesh']['sha256'] or z.get('step_sha256')!=m['meshes'][h]['step']['sha256']:raise ValueError('invalid source-native full component proof')
   rr=z['rows'];half=v.keys//2
   if h!='center':
    k=[a for a in rr if a['stage']=='native key cut']
    if sorted(a['key']for a in k)!=list(range(1,half+1)) or any(a['hand']!=h or a['valid'] is not True or a['solids']!=1 or a['removed_mm3']<=0 or abs(a['marker_before_mm3']-a['marker_after_mm3'])>=1e-7 or abs(a['marker_expected_mm3']-a['marker_after_mm3'])>=1e-7 or a['marker_expected_mm3']<=0 for a in k):raise ValueError('full native actual key/marker evidence missing')
   else:
    if m['variant']=='joined36-narrow':
     e=z.get('delivered_STEP_material_equivalence',{})
     if e.get('native_source_valid') is not True or e.get('parsed_delivered_STEP_valid') is not True or e.get('delivered_STEP_sha256')!=z['step_sha256'] or max(e.get('whole_exact_missing_mm3',math.inf),e.get('whole_exact_added_mm3',math.inf))>=1e-5 or e.get('absolute_volume_difference_mm3',math.inf)>=1e-4 or e.get('relative_volume_difference',math.inf)>=1e-9:raise ValueError('unverified actual delivered STEP material equivalence')
    k=[a for a in rr if a['stage'] in ('key center check','actual native center crossover')]
    if sorted((a['hand'],a['key'])for a in k)!=sorted((hand,i)for hand in ('left','right')for i in range(1,half+1)) or any(a['stage']=='actual native center crossover' and (a['valid'] is not True or a['solids']!=1 or a['removed_mm3']<=0 or abs(a['marker_before_mm3']-a['marker_after_mm3'])>=1e-7) for a in k):raise ValueError('full native center crossover evidence missing')
 archive=p/m['archive']['name'];checked(archive,m['archive'])
 with zipfile.ZipFile(archive) as z:
  if z.testzip() is not None or 'READ-FIRST.txt' not in z.namelist():raise ValueError('invalid proof archive')
  for h,d in m['meshes'].items():
   for key in ('mesh','step','audit'):
    if hashlib.sha256(z.read(d[key]['name'])).hexdigest()!=d[key]['sha256']:raise ValueError('archive evidence mismatch')
  for d in m['render_inputs']:
   if hashlib.sha256(z.read(d['name'])).hexdigest()!=d['sha256']:raise ValueError('archive render input mismatch')
  if 'full_native_proof' in m:
   q=m['full_native_proof']
   for d in [q['prepared_manifest'],*q['component_proofs'].values()]:
    if hashlib.sha256(z.read(d['name'])).hexdigest()!=d['sha256']:raise ValueError('archive native source evidence mismatch')
 return m

def public_asset_url(m,releases,repo):
 p=releases/(m['source_sha']+'.json') if releases else None
 if p is None or not p.is_file():return None
 r=read(p);tag='cad-proof-'+m['source_sha'];name=m['archive']['name'];expected=f'https://github.com/{repo}/releases/download/{tag}/{name}'
 if r.get('tag_name')!=tag or r.get('draft') is not False or r.get('prerelease') is not True:return None
 for a in r.get('assets',[]):
  if a.get('name')==name and a.get('browser_download_url')==expected and a.get('state')=='uploaded' and a.get('size')==m['archive']['bytes'] and a.get('digest')=='sha256:'+m['archive']['sha256']:return expected
 return None

def actions_artifact_link(m,artifacts,repo,now=None):
 # Only actual GitHub REST metadata from the exact proof run authorizes a
 # temporary web artifact link. Never infer an artifact ID or publish one.
 if artifacts is None or not str(m.get('run_id','')).isdigit() or not sha_ok(m.get('source_sha')):return None
 p=artifacts/(m['run_id']+'.json')
 if not p.is_file():return None
 try:listing=read(p)
 except (ValueError,OSError):return None
 rows=listing.get('artifacts')
 if not isinstance(rows,list):return None
 # API page must be complete if total_count is supplied; duplicate artifact
 # names from retries are ambiguous and intentionally fail closed.
 if 'total_count' in listing and listing['total_count']!=len(rows):return None
 found=[a for a in rows if a.get('name')==m['artifact_name']]
 if len(found)!=1:return None
 a=found[0];r=a.get('workflow_run',{});aid=a.get('id');rid=m['run_id']
 if not isinstance(aid,int) or aid<=0 or a.get('expired') is not False or not isinstance(a.get('size_in_bytes'),int) or a['size_in_bytes']<=0:return None
 if str(r.get('id'))!=rid or r.get('head_sha')!=m['source_sha'] or r.get('head_branch')!='feat/portajohn-v22-native':return None
 if r.get('repository_id') is None or r.get('head_repository_id')!=r['repository_id']:return None
 expected=f'https://api.github.com/repos/{repo}/actions/artifacts/{aid}'
 if a.get('url')!=expected or a.get('archive_download_url')!=expected+'/zip':return None
 try:expires=datetime.fromisoformat(a['expires_at'].replace('Z','+00:00'))
 except (KeyError,ValueError,AttributeError):return None
 if expires.tzinfo is None or expires<=(now or datetime.now(timezone.utc)):return None
 return dict(url=f'https://github.com/{repo}/actions/runs/{rid}/artifacts/{aid}',artifact_id=aid,expires_at=expires.isoformat(),source_run=rid,source_sha=m['source_sha'],artifact_name=m['artifact_name'])

def should_replace(existing,new):
 return not(existing and existing['scope']=='full-lower' and new['scope']!='full-lower')

def collect(incoming,dest,sha,run):
 dest.mkdir(parents=True,exist_ok=True);rows={};bad={}
 # Keep only previously validated gallery PNGs; never infer a build from a missing artifact.
 for k in VARIANTS:
  p=dest/k
  if p.is_dir():
   try:
    m=read(p/'manifest.json');valid_manifest(m);validate_images(p,m);rows[k]=m
   except Exception:shutil.rmtree(p)
 for k in VARIANTS:
  paths=[incoming/('gallery-full-'+k),incoming/('gallery-'+k)] if k in FULL_NATIVE_VARIANTS else [incoming/('gallery-'+k)]
  for p in paths:
   if not p.is_dir():continue
   try:
    m=validate_artifact(p,sha,run)
    if m['variant']!=k or m['artifact_name']!=p.name:raise ValueError('artifact directory/variant mismatch')
   except Exception as e:bad[k if p.name=='gallery-'+k else p.name]=str(e);continue
   # Never overwrite a verified full layout with a new representative.
   if not should_replace(rows.get(k),m):continue
   q=dest/k;q.mkdir(exist_ok=True)
   for f in ('manifest.json','top.png','bottom.png','iso.png'):shutil.copy2(p/f,q/f)
   rows[k]=m
   if m['scope']=='full-lower':break
 if not rows or not any(m['source_sha']==sha and m['run_id']==run for m in rows.values()):raise RuntimeError('no current successful variant; refuse gallery update')
 return rows,bad

def present(dest,rows,sha,repo,releases,bad,artifacts=None):
 ordered=[(k,rows[k]) for k in VARIANTS if k in rows]
 for _,m in ordered:valid_manifest(m)
 full=[(k,m) for k,m in ordered if m['scope']=='full-lower' and m['lower_cuts']==m['key_count']]
 reps=[(k,m) for k,m in ordered if (k,m) not in full]
 full_ids=[k for k,m in full];rep_ids=[k for k,m in reps];pending=[k for k in VARIANTS if k not in full_ids]+[k for k in PENDING_NATIVE if k not in VARIANTS]
 title=lambda k: VARIANTS[k].title if k in VARIANTS else PENDING_NATIVE[k]
 # The main embedded picture must never pretend a representative proof is
 # a fully populated keyboard. If no full proof exists, leave any prior gallery
 # branch untouched; the bootstrap source README has no promised image.
 if not full:raise RuntimeError('no verified fully populated variant; refuse main gallery replacement')
 cols=1 if len(full)==1 else 2;w=1100 if cols==1 else 700;h=720 if cols==1 else 460
 pending_text=', '.join(title(k) for k in pending)
 pending_lines=textwrap.wrap(pending_text,width=95 if cols==1 else 120) if pending else []
 footer=45+32*len(pending_lines) if pending else 20
 img=Image.new('RGB',(cols*w,100+math.ceil(len(full)/cols)*h+footer),'#101b27');d=ImageDraw.Draw(img)
 font=lambda n,b=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
 d.text((25,16),'PORTA JOHN · fully populated native CAD',font=font(33,True),fill='#8de7d1')
 d.text((25,61),f'{len(full)}/{len(set(VARIANTS)|set(PENDING_NATIVE))} layouts have every lower cut · engineering previews · evaluated {sha[:12]}',font=font(19),fill='#edf6fa')
 for i,(k,m) in enumerate(full):
  x=(i%cols)*w;y=100+(i//cols)*h;v=variant_for_manifest(k,m['scope']);p=dest/k
  d.rectangle((x+9,y+8,x+w-9,y+h-8),fill='#182837');d.text((x+22,y+18),v.title,font=font(25,True),fill='#8de7d1');d.text((x+22,y+51),f'{v.lower_cuts}/{v.keys} lower cuts · {m["source_sha"][:12]}'+(' · retained last verified' if m['source_sha']!=sha else ''),font=font(18),fill='#edf6fa')
  with Image.open(p/'iso.png') as im:
   im.thumbnail((w-36,h-100));img.paste(im,(x+(w-im.width)//2,y+85))
 if pending_lines:
  y=100+math.ceil(len(full)/cols)*h+10;d.text((25,y),'FULL POPULATION PENDING',font=font(21,True),fill='#efc078')
  for j,line in enumerate(pending_lines):d.text((25,y+32+j*32),line,font=font(18),fill='#b9cdd9')
 downloads={}
 # This index describes geometry previews, not catalog-current label evidence.
 manufacturing={k:dict(print_eligible=False,native_label_verified=False,reason='engineering preview only; current native part/revision mark and physical qualification unverified') for k,m in ordered}
 md=['# Porta John native gallery','','Actual source-generated CAD. Engineering previews, not released print kits. Current native part/revision labels and print eligibility are not verified.','',f'Last evaluated source: [`{sha[:12]}`](https://github.com/{repo}/commit/{sha}). Each image names its own last successful source commit.','','## Fully populated native variants','','Every lower switch position is cut. Final fastening, full electrical routing, physical fit and support-free printing are still separate gates.','']
 def card(k,m):
  v=variant_for_manifest(k,m['scope'])
  md.extend([f'### {v.title}',f'![Actual native {v.title}](./{k}/iso.png)','','[Top](./'+k+'/top.png) · [Underside](./'+k+'/bottom.png) · [Proof manifest](./'+k+'/manifest.json)','',f'{v.size}. {v.caption}. Source [`{m["source_sha"][:12]}`](https://github.com/{repo}/commit/{m["source_sha"]})'+(' (retained last successful proof).' if m['source_sha']!=sha else '.'),''])
  url=public_asset_url(m,releases,repo)
  if url:
   md.append(f'[Download engineering proof STEP/STL ZIP]({url})');downloads[k]=dict(kind='published-prerelease',url=url)
  else:
   link=actions_artifact_link(m,artifacts,repo)
   if link:
    md.append(f'[Download engineering proof STEP/STL ZIP]({link["url"]}) — temporary Actions artifact; expires {link["expires_at"][:10]} UTC, GitHub sign-in may be required. [Run details](https://github.com/{repo}/actions/runs/{m["run_id"]}).');downloads[k]=dict(kind='temporary-actions-artifact',**link)
   else:
    md.append(f'[Actions run](https://github.com/{repo}/actions/runs/{m["run_id"]}) — no current verified nonexpired download link or published durable proof asset.');downloads[k]=dict(kind='none')
  md.append('Current native part/revision label not verified; engineering review only, not print-eligible.')
  md.append('')
 for k,m in full:card(k,m)
 if pending:md.extend(['## Full population pending','',' · '.join(title(k) for k in pending),''])
 if reps:
  md.extend(['## Representative engineering proofs','','**Not complete layouts.** These native stock and rim models have three lower switch cuts per hand; joined centers are unpopulated stock. Missing pockets are intentional proof scope, not the finished design. These images and ZIPs are for engineering review only.',''])
  for k,m in reps:card(k,m)
 missing=[VARIANTS[k].title for k in VARIANTS if k not in rows]
 if missing:md.extend(['## No verified image yet',', '.join(missing)+'.',''])
 md.extend(['Proof geometry, wiring and firmware are separate. A representative part must not be printed as a full keyboard.'])
 img.save(dest/'gallery.png',optimize=True);(dest/'README.md').write_text('\n'.join(md)+'\n');(dest/'index.json').write_text(json.dumps(dict(schema=1,engineering_preview_only=True,print_eligible=False,native_label_verified=False,manufacturing=manufacturing,last_evaluated_source_sha=sha,available=list(rows),full_available=full_ids,representative_available=rep_ids,pending_full=pending,variants=rows,failed_current=bad,downloads=downloads),indent=2))

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--incoming',type=Path,required=True);ap.add_argument('--dest',type=Path,required=True);ap.add_argument('--sha',required=True);ap.add_argument('--run-id',required=True);ap.add_argument('--repo',required=True);ap.add_argument('--release-json-dir',type=Path);ap.add_argument('--artifact-json-dir',type=Path);a=ap.parse_args();rows,bad=collect(a.incoming,a.dest,a.sha,a.run_id);present(a.dest,rows,a.sha,a.repo,a.release_json_dir,bad,a.artifact_json_dir)
 print('verified gallery',len(rows),'failed',bad,flush=True)
if __name__=='__main__':main()
