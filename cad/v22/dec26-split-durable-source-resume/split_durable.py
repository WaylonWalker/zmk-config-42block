"""Serial source-native split proof with durable verified checkpoints.
No owner/reference CAD input. Resume only source-born checkpoint and preparation
from same source digest/commit, externally pinned manifest SHA. Final actual
native/marker/inside-wall/strict raw gates still required. Resuming from STEP
changes native operation process chronology; never pretend identical raw bytes.
"""
import argparse,hashlib,json,os,sys,subprocess,zipfile
from pathlib import Path

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p):return json.loads(Path(p).read_text())
def write(p,q):Path(p).write_text(json.dumps(q,indent=2))
def file_row(p,base):return dict(path=str(p.relative_to(base)),sha256=sha(p),bytes=p.stat().st_size)
def main():
 a=argparse.ArgumentParser();a.add_argument('--source-root',type=Path,required=True);a.add_argument('--output',type=Path,required=True);a.add_argument('--preset',choices=['split36','original42','extended54'],required=True);a.add_argument('--part',choices=['left','right'],required=True);a.add_argument('--pause-after',type=int,help='finish this many native key cuts then checkpoint and exit, no final claim');a.add_argument('--resume-manifest',type=Path);a.add_argument('--resume-sha256');a.add_argument('--bundle',type=Path,help='optional local durable checkpoint ZIP including prep + exact checkpoint');k=a.parse_args();assert bool(k.resume_manifest)==bool(k.resume_sha256);root=k.source_root.resolve();out=k.output.resolve();p=out/'prepare';assert p.is_dir(),'run committed original source split_full_ci.py prepare first';sys.path.insert(0,str(root));import split_full_ci as src
 from family import resolve,build_split_layout,split_stock_parameters,split_native_transform,cq,V
 from family_rim import build_rim
 from family_proof import cut,common,valid,placed
 from split_stock import guard_tool
 h=k.part;name=k.preset;prep,pm=src.verify(out,name);f=resolve(name);keys=build_split_layout(f);stockparams=split_stock_parameters(f);count=len(keys);base=out/h;base.mkdir(exist_ok=True);t=common(src.load(p/'lower-native-full.step'),cq.Solid.makeBox(60,60,30.1,V(-30,-30,-20)));assert valid(t)
 start=0;rows=[];history=[]
 if k.resume_manifest:
  mfile=k.resume_manifest.resolve();assert sha(mfile)==k.resume_sha256.lower(),'resume manifest externally pinned SHA mismatch';m=read(mfile);assert m['source_only'] and m['status']=='paused native source checkpoint; NOT final proof' and m['source_digest']==pm['source_digest'] and m['source_commit']==pm['source_commit'] and m['preset']==name and m['part']==h and m['prepare_manifest_sha256']==sha(p/'manifest.json');rec=m['checkpoint'];cp=mfile.parent/rec['path'];assert cp.parent==mfile.parent and cp.is_file() and cp.stat().st_size==rec['bytes'] and sha(cp)==rec['sha256'];s=src.load(cp);start=m['completed_native_key_cuts'];rows=m['rows'];history=m.get('resume_history',[])+[dict(prior_checkpoint_manifest_sha256=sha(mfile),resumed_after=start)];assert len(rows)==start and 0<start<=count and all(r['index']==i+1 and r['valid'] and r['solids']==1 and abs(r['marker_after_mm3']-r['marker_expected_mm3'])<1e-7 for i,r in enumerate(rows));assert abs(s.Volume()-m['native_checkpoint_volume_mm3'])<.01,'checkpoint readback volume discrepancy'
  # Check exact native markers on actual resumed solid, not just stored report.
  for i in range(start):
   w=src.marker(keys[i],h);assert abs(src.overlap(s,w)-w.Volume())<1e-7,('resumed source marker',i+1)
 else:s=src.load(p/f'{h}-well.step')
 stop=k.pause_after if k.pause_after is not None else count;assert start<=stop<=count and (stop>start or stop==count)
 def checkpoint(i,body):
  d=base/f'checkpoint-{i:02}';d.mkdir(exist_ok=False);cp=d/'native.step';src.save_shape(body,cp);q=dict(source_only=True,status='paused native source checkpoint; NOT final proof',source_digest=pm['source_digest'],source_commit=pm['source_commit'],preset=name,part=h,prepare_manifest_sha256=sha(p/'manifest.json'),completed_native_key_cuts=i,checkpoint=file_row(cp,d),native_checkpoint_volume_mm3=body.Volume(),rows=rows,resume_history=history);write(d/'manifest.json',q);print('DURABLE',d,sha(d/'manifest.json'),flush=True);return d
 last=None
 for i in range(start,stop):
  key=keys[i];v=placed(t,key,h);w=src.marker(key,h);before=src.overlap(s,w);bv=s.Volume();q=cut(s,v);assert valid(q);after=src.overlap(q,w);assert abs(before-after)<1e-7 and abs(after-w.Volume())<1e-7 and bv-q.Volume()>1e-6;row=dict(stage='actual native lower cut',index=i+1,removed_mm3=bv-q.Volume(),marker_before_mm3=before,marker_after_mm3=after,marker_expected_mm3=w.Volume(),valid=True,solids=1);rows.append(row);print(row,flush=True);s=q
  if (i+1)%3==0 or i+1==stop:last=checkpoint(i+1,s)
 if k.pause_after is not None:
  assert last is not None,'pause must produce a new checkpoint'
  if k.bundle:
   k.bundle.parent.mkdir(parents=True,exist_ok=True);assert not k.bundle.exists();payload=[p/'manifest.json',*[p/r['path']for r in pm['generated_inputs']],last/'manifest.json',last/'native.step'];
   with zipfile.ZipFile(k.bundle,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
    for pf in payload:z.write(pf,str(pf.relative_to(out)))
    z.writestr('READ-FIRST.txt',f'Source-only native split checkpoint {name} {h}, {stop}/{count}. NOT printable. Verify external manifest digest {sha(last/"manifest.json")} on resume. Extract to new proof directory. No owner reference geometry.\n')
   print('BUNDLE SHA256',sha(k.bundle),str(k.bundle),flush=True)
  return
 assert stop==count and len(rows)==count
 # Match source original final all-keys STEP roundtrip before rim operation.
 if last is not None:s=src.load(last/'native.step')
 r,_=build_rim(f);r=split_native_transform(r,f);r=r if h=='right' else r.mirror('YZ');assert r.BoundingBox().zmin>2.6;bv=s.Volume();z=cut(s,r);assert valid(z);rows.append(dict(stage='actual native rim',removed_mm3=bv-z.Volume(),valid=True,solids=1,marker_change_mm3=0.,proof='strict source rim / marker Z disjointness'));s=z
 w=guard_tool(keys,stockparams);w=w if h=='right' else w.mirror('YZ');stock=src.load(p/f'{h}-stock.step');before=common(stock,w);after=common(s,w);added=cut(after,before).Volume();removed=cut(before,after).Volume();assert max(added,removed)<1e-5;rows.append(dict(stage='complete standalone preserved 4mm inside wall',stock_guard_volume_mm3=before.Volume(),added_mm3=added,removed_mm3=removed,valid=True))
 for i,key in enumerate(keys):
  m=src.marker(key,h);assert abs(src.overlap(s,m)-m.Volume())<1e-7,('final actual marker',i+1)
 final=base/'final';final.mkdir(exist_ok=False);sp=final/f'{h}.step';mp=final/f'{h}.stl';src.save_shape(s,sp);s.exportStl(str(mp),.035,.12,relative=False);raw=subprocess.run([sys.executable,str(root/'audit_raw_stl.py'),str(mp)],capture_output=True,text=True);(final/'raw-audit-run.log').write_text(raw.stdout+raw.stderr);assert raw.returncode==0,'no mesh repair';q=dict(source_only=True,source_digest=pm['source_digest'],source_commit=pm['source_commit'],preset=name,part=h,key_count=count,rows=rows,final_volume_mm3=s.Volume(),status='native exact raw source gate pass; independent stronger T3 gate still required',step_sha256=sha(sp),mesh_sha256=sha(mp),prepare_manifest_sha256=sha(p/'manifest.json'),resume_history=history);write(final/'proof.json',q);print('COMPLETE BASE NATIVE',h,name,flush=True)
if __name__=='__main__':main()
