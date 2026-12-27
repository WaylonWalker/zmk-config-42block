"""Build a real full-population gallery artifact from same-run native components.
Every component was generated from exact source-only prepared geometry.
Source, preparation manifest, mesh/STEP hashes, native per-key marker gates,
and independent raw topology all checked before rendering/export.
"""
from pathlib import Path
import argparse,json,hashlib,os,re,tempfile,subprocess,shutil,zipfile,math
from variants import FULL_NATIVE_VARIANTS,artifact_name_for
from build_variant import HERE,read,digest,metadata,copy_file,audit_raw,banner
def source_digest(root):
 h=hashlib.sha256()
 for p in sorted(root.rglob('*.py')):
  if '__pycache__' not in p.parts:h.update(str(p.relative_to(root)).encode()+b'\0'+p.read_bytes()+b'\0')
 return h.hexdigest()
def finite_num(n):return isinstance(n,(int,float)) and math.isfinite(n)
def validate(variant,inp,src,sha,run):
 v=FULL_NATIVE_VARIANTS[variant];p=inp/'prepare';m=read(p/'manifest.json')
 if not re.fullmatch('[0-9a-f]{40}',sha) or not str(run).isdigit():raise ValueError('invalid exact run source')
 if m.get('source_only') is not True or m.get('source_commit')!=sha or m.get('variant')!=v.preset or m.get('status')!='prepared' or m.get('source_digest')!=source_digest(src):raise ValueError('invalid source preparation proof')
 for r in m['generated_inputs']:
  f=(p/r['path']).resolve()
  if not f.is_relative_to(p.resolve()) or not f.is_file() or f.stat().st_size!=r['bytes'] or digest(f)!=r['sha256']:raise ValueError('same-run preparation input mismatch')
 prep_hash=digest(p/'manifest.json');half=v.keys//2
 if variant=='joined36-compact':
  r=m['route']
  if len(r['hardware'])!=5 or any(max(x['guard_overlap_mm3'],x['route_overlap_mm3'])>=1e-5 for x in r['hardware']) or len(r['wire_witness'])!=9 or any(x['missing_mm3']>=1e-5 for x in r['wire_witness']) or len(r['mouth_join'])!=6 or any(x['join_mm3']<=1e-4 for x in r['mouth_join']) or r['above_floor_guard_missing_mm3']>=1e-5 or r['route_z_bounds_mm'][1]>=r['marker_z_bounds_mm'][0]:raise ValueError('compact actual native route guard mismatch')
 rows={}
 for h in v.parts:
  q=inp/h;z=read(q/'proof.json');rr=z['rows']
  if z.get('source_only') is not True or z.get('source_commit')!=sha or z.get('source_digest')!=m['source_digest'] or z.get('source_prepare_manifest_sha256')!=prep_hash or z.get('variant')!=v.preset or z.get('part')!=h or z.get('status')!='native engineering proof exact raw topology pass':raise ValueError('component same-run source proof mismatch: '+h)
  if z.get('mesh_sha256')!=digest(q/f'{h}.stl') or z.get('step_sha256')!=digest(q/f'{h}.step'):raise ValueError('component actual native file hash mismatch')
  if h!='center':
   k=[a for a in rr if a['stage']=='native key cut']
   if sorted(a['key'] for a in k)!=list(range(1,half+1)) or any(a['hand']!=h or not a['valid'] or a['solids']!=1 or a['removed_mm3']<=0 or abs(a['marker_before_mm3']-a['marker_after_mm3'])>=1e-7 or abs(a['marker_expected_mm3']-a['marker_after_mm3'])>=1e-7 or a['marker_expected_mm3']<=0 for a in k):raise ValueError('incomplete actual native full lower key/marker evidence')
   expected=['native rim','shared route'] if variant=='joined36-compact' else ['native rim']
   for stage in expected:
    a=[a for a in rr if a['stage']==stage]
    if len(a)!=1 or not a[0]['valid'] or a[0]['solids']!=1 or a[0]['marker_change_mm3']!=0:raise ValueError('post key marker guard')
  else:
   if variant=='joined36-narrow':
    e=z.get('delivered_STEP_material_equivalence',{})
    if e.get('native_source_valid') is not True or e.get('parsed_delivered_STEP_valid') is not True or e.get('delivered_STEP_sha256')!=z['step_sha256'] or max(e.get('whole_exact_missing_mm3',math.inf),e.get('whole_exact_added_mm3',math.inf))>=1e-5 or e.get('absolute_volume_difference_mm3',math.inf)>=1e-4 or e.get('relative_volume_difference',math.inf)>=1e-9:raise ValueError('unverified actual delivered STEP material equivalence')
   k=[a for a in rr if a['stage'] in ('key center check','actual native center crossover')]
   if sorted((a['hand'],a['key'])for a in k)!=sorted((hand,i)for hand in ('left','right')for i in range(1,half+1)):raise ValueError('missing actual center crossover checks')
   for a in k:
    if a['stage']=='actual native center crossover':
     if not a['valid'] or a['solids']!=1 or a['removed_mm3']<=0 or abs(a['marker_before_mm3']-a['marker_after_mm3'])>=1e-7:raise ValueError('failed actual center crossover')
    elif a.get('status') not in ('strict disjoint conservative native seam AABB','exact no overlap'):raise ValueError('non-native center check')
   for hand in ('left','right'):
    for stage in ('center well','center rim'):
     a=[a for a in rr if a['stage']==stage and a['hand']==hand]
     if len(a)!=1 or not(a[0].get('valid') is True and a[0].get('solids')==1 or a[0].get('status')=='exact no overlap'):raise ValueError('actual center well/rim missing')
  rows[h]=z
 return v,m,rows
def main():
 a=argparse.ArgumentParser();a.add_argument('variant',choices=FULL_NATIVE_VARIANTS);a.add_argument('--input',type=Path,required=True);a.add_argument('--source-dir',type=Path,required=True);a.add_argument('--output',type=Path,required=True);a.add_argument('--sha',default=os.environ.get('GITHUB_SHA'));a.add_argument('--run-id',default=os.environ.get('GITHUB_RUN_ID'));x=a.parse_args();v,m,rows=validate(x.variant,x.input,x.source_dir,x.sha,x.run_id);out=x.output.resolve();out.mkdir(parents=True,exist_ok=False);meshes={};msh={}
 copy_file(x.input/'prepare/manifest.json',out/'preparation-proof.json')
 for h in v.parts:
  q=x.input/h;d=out/f'{h}-full-lower.stl';msh[h]=d
  copy_file(q/f'{h}.stl',d);copy_file(q/f'{h}.step',d.with_suffix('.step'));copy_file(q/'proof.json',out/f'{h}-native-proof.json')
  r=audit_raw(d);j=out/f'{h}-raw.json';j.write_text(json.dumps(r,indent=2));meshes[h]={'mesh':metadata(d),'step':metadata(d.with_suffix('.step')),'audit':metadata(j),'triangles':r['triangles']}
 with tempfile.TemporaryDirectory(prefix='full-source-gallery-') as t:
  t=Path(t);subprocess.run(['g++','-O3','-std=c++17',str(HERE/'raster.cpp'),'-o',str(t/'raster')],check=True);subprocess.run([str(t/'raster'),*[str(msh[h])for h in v.parts]],cwd=t,check=True)
  for name,label in [('top','TOP'),('bottom','UNDERSIDE'),('iso','ISOMETRIC')]:banner(t/f'proof-{name}.ppm',out/f'{name}.png',v,x.sha,label)
 archive=out/f'portajohn-{x.variant}-{v.scope}-{x.sha[:12]}-engineering-proof.zip'
 with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
  for p in sorted(out.iterdir()):
   if p.suffix in ('.step','.stl','.json','.log') and p.is_file():z.write(p,p.name)
  z.writestr('READ-FIRST.txt',f'{v.title}\nSource {x.sha}\n{v.caption}\nEngineering preview only; not released print kit. Current native part/revision mark not verified; not print-eligible.\n')
 manifest={'schema':1,'variant':x.variant,'title':v.title,'size':v.size,'source_sha':x.sha,'run_id':x.run_id,'artifact_name':artifact_name_for(x.variant,v.scope),'scope':v.scope,'key_count':v.keys,'lower_cuts':v.lower_cuts,'caption':v.caption,'source_only':True,'raw_topology_pass':True,'engineering_preview_only':True,'print_eligible':False,'native_label_verified':False,'meshes':meshes,'render_inputs':[metadata(msh[h])for h in v.parts],'images':{p:metadata(out/f'{p}.png')for p in ('top','bottom','iso')},'archive':metadata(archive),'full_native_proof':{'prepared_manifest':metadata(out/'preparation-proof.json'),'component_proofs':{h:metadata(out/f'{h}-native-proof.json')for h in v.parts},'source_digest':m['source_digest']}}
 (out/'manifest.json').write_text(json.dumps(manifest,indent=2));print('full actual native gallery ready',x.variant,x.sha,flush=True)
if __name__=='__main__':main()
