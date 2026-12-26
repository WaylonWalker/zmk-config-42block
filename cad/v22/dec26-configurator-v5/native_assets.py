"""Build preview assets from actual checked-in native source, no donor or proxy mesh.
Preview is native stock + rounded capwell + provisional cap assembly; not a full
switch/body/electronics release. Source and generated mesh hashes made explicit.
"""
from pathlib import Path
import sys,json,math,hashlib,struct,subprocess,os
from dataclasses import replace
import cadquery as cq
from preset_contract import normalize,selection
BASE=Path(__file__).resolve().parent
V22=BASE.parent;REPO=V22.parent.parent
RUNTIME=BASE/'runtime';RUNTIME.mkdir(exist_ok=True)
OLD=V22/'dec26-configurator-compact-candidate'
FAM=V22/'dec26-compact36';COMBINED=FAM/'combined-candidate'
JOINED_FAM=V22/'dec26-joined-family-full-source-ci'
CAP_STD=V22/'dec25-followup/standard-cap-transverse'
CAP_SADDLE=V22/'dec25-swarm/saddle-v23'
MAC15=V22/'dec26-macro15-cold-source-rebuild/source'
V=cq.Vector
def digest(p):
 h=hashlib.sha256()
 with open(p,'rb')as f:
  for chunk in iter(lambda:f.read(1<<20),b''):h.update(chunk)
 return h.hexdigest()
def pin(p):
 p=Path(p).resolve();assert REPO in p.parents and p.is_file()
 return dict(path=str(p.relative_to(REPO)),sha256=digest(p),bytes=p.stat().st_size)
def stl_info(p):
 with p.open('rb')as f: head=f.read(84)
 assert len(head)==84
 n=struct.unpack('<I',head[80:84])[0];assert n>0 and p.stat().st_size==84+50*n
 return dict(triangles=n,mesh_sha256=digest(p))
def one(q,label):
 assert q.isValid() and len(q.Solids())==1 and q.Volume()>0,(label,q.isValid(),len(q.Solids()))
 return q
def save(q,d,name):
 d.mkdir(exist_ok=True,parents=True);q=one(q,name)
 step=d/(name+'.step');stl=d/(name+'.stl')
 cq.exporters.export(q,str(step));q.exportStl(str(stl),.035,.15,relative=False)
 reload=cq.importers.importStep(str(step)).val();one(reload,name+' STEP reload')
 return dict(step=str(step.relative_to(REPO)),stl=str(stl.relative_to(REPO)),source=pin(step),mesh_info=stl_info(stl),valid=True,volume_mm3=q.Volume())
def cap_assets():
 d=RUNTIME/'caps';d.mkdir(exist_ok=True)
 catalog=d/'caps.json'
 sources=[CAP_STD/'standard_shell_v22_transverse.py',CAP_SADDLE/'saddle_r6_v23.py',CAP_SADDLE/'saddle_native_v22.py',CAP_SADDLE/'saddle_v22_trial.py']
 evidence=[pin(p)for p in sources]
 if catalog.exists():
  a=json.loads(catalog.read_text())
  if a.get('source_evidence')==evidence and all((REPO/x['stl']).is_file()and stl_info(REPO/x['stl'])==x['mesh_info']for x in a['caps'].values()):return a
 sys.path.insert(0,str(CAP_STD));from standard_shell_v22_transverse import cap as standard
 sys.path.insert(0,str(CAP_SADDLE));from saddle_r6_v23 import cap as saddle,Saddle
 caps={}
 for n,q in [('standard',standard()),('saddle',saddle(Saddle(),False,1.))]:
  caps[n]=save(q,d,n)
 a=dict(scope='Actual standard and saddle source-native cap BReps; direct review tessellation, not a physical cap-seat certification.',caps=caps,source_evidence=evidence)
 catalog.write_text(json.dumps(a,indent=2));return a
def family_source(contract):
 # Each actual preview runs in its own subprocess. Refuse mixed module imports
 # if another family was already loaded into the same Python interpreter.
 paths=(JOINED_FAM,) if contract.source_family=='joined-family' else (FAM,COMBINED)
 expected=(paths[-1]/'family.py').resolve()
 current=sys.modules.get('family')
 if current is not None and Path(current.__file__).resolve()!=expected:raise RuntimeError('Native family changed; use a fresh preview subprocess')
 for p in paths:sys.path.insert(0,str(p))
 import family
 assert Path(family.__file__).resolve()==expected
 return family,paths

def rrect(cx,cy,w,d,r,z0,z1):
 w0=cq.Sketch().rect(w,d).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((cx,cy,z0))
 return cq.Solid.extrudeLinear(w0,[],V(0,0,z1-z0))
def family_bodies(model,assembly,offset):
 contract=selection(model,assembly,offset)
 model,assembly,offset=normalize(model,assembly,offset)
 f,paths=family_source(contract)
 preset=f.resolve(contract.source_preset)
 if model=='wide36':preset=replace(preset,outward_offset_mm=offset)
 if assembly=='split' and preset.outward_offset_mm:preset=replace(preset,outward_offset_mm=0.)
 parts,meta=f.build_assembly_stock(preset,electronics=f.Electronics(mode=assembly))
 tool,well_meta=(f.build_split_rounded_well(preset) if assembly=='split' else f.build_rounded_well(preset))
 # Native authored equal-offset 1mm capwell rim, constructed from same exact profile.
 from family_rim import build_rim
 rim,rim_meta=build_rim(preset)
 if assembly=='split':rim=f.split_native_transform(rim,preset)
 cutters=[tool,tool.mirror('YZ'),rim,rim.mirror('YZ')]
 result={}
 for n,q in parts.items():
  v=one(q.cut(*cutters).clean(),n+' source rounded well+rim')
  assert v.Volume()<=q.Volume()+1e-7
  result[n]=v
 specs=f.family_spec(preset,electronics=f.Electronics(mode=assembly));keys=specs['keys']
 # family_spec's key frame is the actual native family layout, no JS copy.
 for k in keys:k['z']=17.
 scope='Native '+('independent two-half'if assembly=='split' else 'joined three-piece')+' stock, native rounded capwell and 1mm rim; provisional native cap poses. No repeated switch cuts, USB/controller, wiring, M4, or physical fit certification.'
 # Guard actual source metadata AND native body bounds against the public SKU.
 width=(specs['split_contract']['half_width_mm'] if assembly=='split' else specs['stock_width_mm'])
 depth=specs['stock_depth_mm']
 assert len(keys)==contract.keys and abs(width-contract.width_mm)<1e-6 and abs(depth-contract.depth_mm)<1e-6,(contract,width,depth,len(keys))
 bbs={n:q.BoundingBox() for n,q in result.items()}
 if assembly=='joined':
  assert abs(max(b.xmax for b in bbs.values())-min(b.xmin for b in bbs.values())-contract.width_mm)<.01
  assert abs(max(b.ymax for b in bbs.values())-min(b.ymin for b in bbs.values())-contract.depth_mm)<.01
 else:
  assert all(abs(b.xlen-contract.width_mm)<.01 and abs(b.ylen-contract.depth_mm)<.01 for b in bbs.values())
 specs['preview_contract']={'model':model,'source_preset':contract.source_preset,'source_family':contract.source_family,'width_mm':contract.width_mm,'depth_mm':contract.depth_mm,'native_body_bounds_mm':{n:[b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax]for n,b in bbs.items()}}
 if model=='compact289':scope+=' 289mm native compact candidate, not an integrated release.'
 if model=='narrow322':scope+=' 322mm native narrow source, not a compact substitute or integrated release.'
 libpaths=(paths[-1]/'family.py',paths[-1]/'split_stock.py',paths[0]/'case_outer.py',paths[0]/'cap_well_round.py',paths[0]/'family_rim.py',paths[0]/'layout_exact.py',paths[0]/'seam_native.py',BASE/'preset_contract.py')
 evidence=[pin(p)for p in libpaths]
 return result,keys,specs,scope,evidence
def macro_bodies(model):
 if model=='macro3':
  # Actual previous native solid sample source, not a fake stock.
  sys.path.insert(0,str(OLD/'solid_src'))
  import solid_macropad as sm
  design=sm.Design();body,stock,native,report=sm.build(design);pitch=design.pitch
  ks=[(k['x'],k['y'])for k in report['keys']]
  evidence=[pin(OLD/'solid_src/solid_macropad.py'),pin(OLD/'solid_src/generate.py')]
  scope='Actual source-native solid 1×3 sample: repeated provisional full negative and peaked wire raceway. Physical fit/support-free print unverified.'
  dim=[report['dimensions']['width'],report['dimensions']['depth'],design.height]
 elif model=='macro9':
  # Recovery repo does not contain the later full compact housing. Rebuild only
  # the owner's 92x84 source-dimension layout study, never pretend hardware.
  pitch=19.;ks=[(x,y)for y in(-19,0,19)for x in(-10,9,28)]
  body=rrect(0,0,92,84,5,0,18).cut(rrect(9,0,60,60,3,10.1,19)).clean()
  evidence=[pin(Path(__file__))]
  scope='Native 92×84 compact 3×3 stock/well study from stated dimensions; no recovered controller/cover/battery/full switch negatives in this preview.'
  dim=[92,84,18]
 elif model=='macro15':
  # Actual cold source stock/well parameters from native Macro15 checkpoint.
  # Use source dimensions directly, same actual sketch + top chamfer source.
  pitch=19.;ks=[(x,y)for y in(-8,11,30)for x in(-38,-19,0,19,38)]
  body=rrect(-1,-17,116,148,6,0,18)
  es=[e for e in body.Edges()if abs(e.BoundingBox().zmin-18)<1e-7 and abs(e.BoundingBox().zmax-18)<1e-7]
  body=one(body.chamfer(1.2,None,es),'actual Macro15 source top chamfer')
  body=body.cut(rrect(0,11,98,60,3,10.1,19)).clean()
  evidence=[pin(MAC15/'narrow_merged.py'),pin(Path(__file__))]
  scope='Native Macro15 outer stock and rounded keywell source dimensions; full lower, routing, controller, cover and M4 not included in fast scene.'
  dim=[116,148,18]
 else: raise ValueError(model)
 keys=[dict(x=x,y=y,z=17.,rotation=0.,profile='standard',hand='whole',source_id=str(i+1))for i,(x,y)in enumerate(ks)]
 return {'whole':one(body,model)},keys,dict(key_count=len(keys),stock_width_mm=dim[0],stock_depth_mm=dim[1],stock_height_mm=dim[2],pitch_mm=pitch),scope,evidence
def catalog_key(model,assembly,offset):
 model,assembly,offset=normalize(model,assembly,offset)
 if model.startswith('macro'):return model
 return f'{model}-{assembly}'+(f'-{offset:g}'.replace('.','p')if model=='wide36'and assembly=='joined'else'')
def scene_source(model='original42',assembly='joined',offset=9.5):
 model,assembly,offset=normalize(model,assembly,offset)
 key=catalog_key(model,assembly,offset);d=RUNTIME/key;d.mkdir(exist_ok=True)
 caps=cap_assets()
 if model.startswith('macro'):parts,keys,spec,scope,evidence=macro_bodies(model)
 else:parts,keys,spec,scope,evidence=family_bodies(model,assembly,offset)
 assets={};instances=[]
 def inst(asset,p,label,role,translation,rotation,rgb,hand):
  return dict(id=label,label=label,role=role,hand=hand,asset=asset,source=p['source'],evidence=evidence+caps['source_evidence'],mesh_file=str(REPO/p['stl']),mesh_info=p['mesh_info'],scope=scope,status='source-native-review',frame='local'if role=='cap'else'world',pose_class='provisional_cap_height'if role=='cap'else'actual_native_body',translation_mm=translation,rotation_xyz_deg=[0,0,rotation],explode_mm=[0,0,0],rgb=rgb,material='plastic')
 for n,q in parts.items():
  asset='body-'+n;p=save(q,d,asset);assets[asset]=p;instances.append(inst(asset,p,n+' actual native body','case',[0,0,0],0,[52,61,69]if n!='center'else[61,70,78],n))
 for k in keys:
  profile=k.get('profile','standard');p=caps['caps'][profile];asset='cap-'+profile;assets[asset]=p
  instances.append(inst(asset,p,f"cap-{k.get('hand','whole')}-{k.get('source_id',len(instances))}",'cap',[k['x'],k['y'],k['z']],k['rotation'],[225,216,196],k.get('hand','whole')))
 # Source-pin registry enables existing strict native Blender renderer unchanged.
 reg=dict(generator_sha256=digest(Path(__file__)),key=key,model=model,assembly=assembly,source_evidence=evidence+caps['source_evidence'],assets=assets,scope=scope,keys=keys,spec=spec)
 rp=d/'registry.json';rp.write_text(json.dumps(reg,indent=2))
 scene=dict(schema_version=1,mode='native-preview-studio',variant=key,scope=scope,assembly_fit_certified=False,native_assembly_geometry_verified_by_source_release=False,camera='iso',source_root=str(REPO),registry=str(rp),catalog_sha256=digest(rp),instances=instances,instance_count=len(instances),triangles_instances=sum(p['mesh_info']['triangles']for p in instances))
 (d/'scene.json').write_text(json.dumps(scene,indent=2))
 return key,reg,scene
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--caps',action='store_true');p.add_argument('--model',default='original42');p.add_argument('--assembly',default='joined');p.add_argument('--offset',type=float,default=9.5);u=p.parse_args()
 if u.caps:cap_assets()
 else: print(scene_source(u.model,u.assembly,u.offset)[0],flush=True)
