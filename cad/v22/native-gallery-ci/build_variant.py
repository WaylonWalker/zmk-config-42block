"""Regenerate actual reviewed native parts from committed source only. No artifact donors."""
from pathlib import Path
from variants import VARIANTS
import argparse,hashlib,json,os,shutil,subprocess,sys,tempfile,zipfile,re,importlib.util
from PIL import Image,ImageDraw,ImageFont
HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent

def read(p):return json.loads(p.read_text())
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def metadata(p):return {'name':p.name,'sha256':digest(p),'bytes':p.stat().st_size}
def copy_file(src,dst):
 if not src.is_file() or src.stat().st_size<=0: raise RuntimeError(f'missing generated output: {src}')
 shutil.copy2(src,dst)
def run(cwd,args,log):
 with log.open('a') as f:
  f.write('\nRUN '+str(args)+'\n');f.flush()
  subprocess.run([sys.executable,*map(str,args)],cwd=cwd,stdout=f,stderr=subprocess.STDOUT,check=True)
def audit_raw(path):
 spec=importlib.util.spec_from_file_location('raw_audit',SOURCE/'native-proof-ci/raw_audit.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);q=m.audit(path)
 if not q['topology_pass']:raise RuntimeError(f'raw topology failed: {path.name}: {q}')
 return q

def representative(variant,v,out):
 with tempfile.TemporaryDirectory(prefix='native-gallery-') as d:
  w=Path(d)/'source';shutil.copytree(SOURCE/v.source,w,ignore=shutil.ignore_patterns('*.step','*.stl','*.zip','*.png','__pycache__'))
  log=out/'source-build.log';split=variant.startswith('split');base='split-proof' if split else 'proof'
  if variant=='joined36-compact':
   run(w,['proof_preferred_candidate.py'],log);base='proof-16.5'
  else:
   run(w,['split_proof.py' if split else 'family_proof.py',v.preset],log)
   run(w,['family_rim.py',v.preset,'--mode','split' if split else 'joined'],log)
   if split:run(w,['split_rim_guard.py',v.preset],log)
  p=w/base/v.preset;proof=read(p/'proof.json');expected='STANDALONE_CLOSED_WALL_REPRESENTATIVE_NATIVE_BREP_PASS' if split else 'REPRESENTATIVE_NATIVE_BREP_PASS'
  if proof.get('status')!=expected or proof.get('blocker'):raise RuntimeError(f'proof did not complete: {proof.get("status")}, {proof.get("blocker")}')
  rows=proof['cuts' if split else 'representative_cuts']
  if len(rows)!=6 or any(not r['valid'] or r['solids']!=1 or r['removed_mm3']<=0 for r in rows) or any(sum(r['hand']==h for r in rows)!=3 for h in ('left','right')):raise RuntimeError('incorrect lower cut evidence')
  rim=read(p/'native-rim-proof.json')
  if len(rim['rows'])!=2 or any(not r['valid'] or r['solids']!=1 or max(abs(r['below_z21_9_added_mm3']),abs(r['below_z21_9_removed_mm3']))>1e-5 for r in rim['rows']):raise RuntimeError('native rim evidence failed')
  for h in v.parts:
   src=h+'-representative-rim' if h in ('left','right') else 'center-stock'
   label=h+'-representative' if h in ('left','right') else 'center-unpopulated-stock'
   for ext in ('step','stl'):copy_file(p/f'{src}.{ext}',out/f'{label}.{ext}')
  copy_file(p/'proof.json',out/'geometry-proof.json');copy_file(p/'native-rim-proof.json',out/'rim-proof.json')
  if split:
   if len(proof['inner_guard'])!=2 or any(max(abs(q['removed_mm3']),abs(q['added_mm3']))>1e-5 for q in proof['inner_guard'].values()):raise RuntimeError('split inner wall guard failed')
   rg=read(p/'rim-inside-wall-guard.json')
   if len(rg)!=2 or any(max(abs(q['removed_mm3']),abs(q['added_mm3']))>1e-5 for q in rg):raise RuntimeError('split post-rim wall guard failed')
   copy_file(p/'rim-inside-wall-guard.json',out/'rim-inside-wall-guard.json')
  return {h:out/(h+'-representative.stl' if h in ('left','right') else 'center-unpopulated-stock.stl') for h in v.parts}

def verify_canonical_payload(inp, part, sha):
    build_metadata = inp / f"{part}-build-metadata.json"
    proof = read(build_metadata)
    if (proof["part"] != part or proof["source_commit"] != sha or proof["scope"] != "full"
            or proof["lower_keys_per_side"] != 21 or proof["source_only"] is not True):
        raise RuntimeError(f"canonical scope/source mismatch: {part}")

    required = {
        f"{part}.step", f"{part}.stl", f"{part}-cut-proof.json", f"{part}-raw-mesh.json",
    }
    if part == "center":
        required.update({"center-equivalence.json", "power-holder-proof.json"})
        for component in ("holder", "grip"):
            required.update(f"power-{component}{suffix}" for suffix in (
                ".step", ".stl", "-installed.stl", "-raw-mesh.json",
            ))
    else:
        required.update(f"{part}-{suffix}.json" for suffix in (
            "markers", "rim-proof", "regular-routing-proof", "thumb-routing-proof",
        ))

    records = proof["artifacts"]
    names = {row["name"] for row in records}
    if len(records) != len(required) or names != required:
        raise RuntimeError(f"canonical artifact list mismatch: {part}")
    for row in records:
        path = inp / row["name"]
        if not path.is_file() or path.stat().st_size <= 0 or metadata(path) != row:
            raise RuntimeError(f"canonical artifact integrity mismatch: {path.name}")
    return build_metadata, sorted(required)


def canonical(v, inp, out, sha):
    if inp is None:
        raise RuntimeError("canonical source output path required")
    proofs = {part: verify_canonical_payload(inp, part, sha) for part in v.parts}
    for part, (build_metadata, names) in proofs.items():
        copy_file(build_metadata, out / build_metadata.name)
        for name in names:
            renamed = f"{part}-full-lower{Path(name).suffix}" if name in (
                f"{part}.step", f"{part}.stl",
            ) else name
            copy_file(inp / name, out / renamed)
    return {part: out / f"{part}-full-lower.stl" for part in v.parts}


def banner(ppm,dest,v,sha,view):
 im=Image.open(ppm).convert('RGB');img=Image.new('RGB',(im.width,im.height+140),'#101b27');d=ImageDraw.Draw(img)
 font=lambda n,b=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
 d.text((30,11),v.title+' · '+view,font=font(34,True),fill='#8de7d1');d.text((30,58),v.size+'  |  '+v.caption,font=font(23),fill='#edf6fa');d.text((30,96),'SOURCE '+sha[:12]+'  ·  ENGINEERING PREVIEW ONLY',font=font(22,True),fill='#efc078');img.paste(im,(0,140));img.save(dest,optimize=True)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('variant',choices=VARIANTS);ap.add_argument('--output',type=Path,required=True);ap.add_argument('--canonical-input',type=Path);ap.add_argument('--sha',default=os.environ.get('GITHUB_SHA'));ap.add_argument('--run-id',default=os.environ.get('GITHUB_RUN_ID'));a=ap.parse_args();sha=a.sha;rid=a.run_id
 if not sha or not re.fullmatch('[0-9a-f]{40}',sha) or not rid or not rid.isdigit():raise RuntimeError('exact source SHA and Actions run ID required')
 v=VARIANTS[a.variant];out=a.output.resolve();out.mkdir(parents=True,exist_ok=True);msh=canonical(v,a.canonical_input,out,sha) if a.variant=='joined42' else representative(a.variant,v,out)
 meshes={}
 for h,p in msh.items():
  proof=audit_raw(p);j=out/f'{h}-raw.json';j.write_text(json.dumps(proof,indent=2));meshes[h]={'mesh':metadata(p),'step':metadata(p.with_suffix('.step')),'audit':metadata(j),'triangles':proof['triangles']}
 with tempfile.TemporaryDirectory(prefix='native-gallery-raster-') as t:
  t=Path(t);subprocess.run(['g++','-O3','-std=c++17',str(HERE/'raster.cpp'),'-o',str(t/'raster')],check=True)
  extra=[out/f'power-{k}-installed.stl' for k in ('holder','grip')] if a.variant=='joined42' else []
  for p in extra: audit_raw(p)
  subprocess.run([str(t/'raster'),*[str(msh[h]) for h in v.parts],*map(str,extra)],cwd=t,check=True)
  for name,label in [('top','TOP'),('bottom','UNDERSIDE'),('iso','ISOMETRIC')]:banner(t/f'proof-{name}.ppm',out/f'{name}.png',v,sha,label)
 archive=out/f'portajohn-{a.variant}-{v.scope}-{sha[:12]}-engineering-proof.zip'
 with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
  for p in sorted(out.iterdir()):
   if p.is_file() and p.suffix in ('.step','.stl','.json','.log'):z.write(p,p.name)
  z.writestr('READ-FIRST.txt',f'{v.title}\nSource {sha}\n{v.caption}\nEngineering preview only. Current native part/revision mark not verified; not print-eligible. Do not assume full assembly, physical fit, support-free printing, or firmware.\n')
 manifest={'schema':1,'variant':a.variant,'title':v.title,'size':v.size,'source_sha':sha,'run_id':rid,'artifact_name':'gallery-'+a.variant,'scope':v.scope,'key_count':v.keys,'lower_cuts':v.lower_cuts,'caption':v.caption,'source_only':True,'raw_topology_pass':True,'engineering_preview_only':True,'print_eligible':False,'native_label_verified':False,'meshes':meshes,'render_inputs':[metadata(msh[h]) for h in v.parts]+[metadata(p) for p in extra], 'images':{p:metadata(out/f'{p}.png') for p in ('top','bottom','iso')},'archive':metadata(archive)}
 (out/'manifest.json').write_text(json.dumps(manifest,indent=2))
 print('validated',a.variant,v.scope,v.lower_cuts,sha,flush=True)
if __name__=='__main__':main()
