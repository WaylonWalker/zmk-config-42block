'''Source-native CAD artifact registry. Explicit review scopes, no donor geometry, no silent substitutes.
Regenerate pins only after deliberate human/source checkpoint review, not automatically on rendering.'''
from pathlib import Path
import json,hashlib,argparse
R=Path(__file__).resolve().parents[2];H=Path(__file__).resolve().parent

def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for chunk in iter(lambda:f.read(2**20),b''):h.update(chunk)
 return h.hexdigest()

def main():
 a=argparse.ArgumentParser();a.add_argument('--root',type=Path,default=R);a.add_argument('--out',type=Path,default=H/'catalog.json');args=a.parse_args();r=args.root.resolve()
 cat={'schema_version':1,'scope':'native CAD review artifact registry; no full assembly release or physical fit claims','assets':{},'variants':{},'gallery':{},'policy':{'forbidden_path_components':['private','superseded','donor','reference','original-keyboard'],'release_default':'blocked','pose_states':['native_world','native_local','nominal_layout','provisional_mount','unresolved']}}
 def pin(p):
  q=r/p;return {'path':p,'sha256':sha(q),'bytes':q.stat().st_size} if q.is_file() else {'path':p,'missing':True}
 def asset(id,path,role,scope,variants=('global',),frame='local',color=(125,155,165),material='plastic',evidence=(),status='review',origin='source-native'):
  assert id not in cat['assets'];e={'id':id,'role':role,'source':pin(path),'evidence':[pin(x) for x in evidence],'scope':scope,'allowed_variants':list(variants),'frame':frame,'rgb':list(color),'material':material,'status':status,'provenance':origin};cat['assets'][id]=e;return id
 def variant(id,layout_file,key,parts,scope,coherent=True,required=()):
  cat['variants'][id]={'scope':scope,'layout':pin(layout_file) if layout_file else None,'layout_key':key,'body_parts':parts,'coherent_review_set':coherent,'assembly_release':False,'release_missing':list(required or ('full validated side/center + service plates + exact all fasteners + complete electronics/wiring fit + physical print')) if required else ['complete integrated housing, hardware, wiring and service clearances; physical fit/print unverified'],'stock_review_only':True}
 def sideproof(id,base,split=False):
  assets=[]
  for hand in ('left','right'):
   s=asset(f'{id}-{hand}-representative',f'{base}/{hand}-representative-rim.stl','case',f'{hand}: actual native stock/rim + representative upper/lower cuts; remaining nominal key positions not all cut',variants=(id,),frame='world',evidence=(f'{base}/proof.json',f'{base}/native-rim-proof.json'))
   assets.append({'asset':s,'hand':hand,'native_world':True,'explode_mm':[-25 if hand=='left' else 25,0,0]})
  if not split:
   s=asset(id+'-center-stock',base+'/center-stock.step','case','actual three-part seam center stock; uncut hardware',variants=(id,),frame='world',color=(92,110,122),evidence=(base+'/proof.json',))
   assets.insert(1,{'asset':s,'hand':'center','native_world':True,'explode_mm':[0,0,0]})
  return assets
 joined='configurator/studio-v4-family-slim-v2/family-specs.json';split='split-family-slim-v2/family-specs-split.json';combined='family-combined-candidate/family-specs-joined.json'
 for key in ('wide36','narrow36','extended54'):
  id='joined-'+key;variant(id,joined,key,sideproof(id,'variant-family/proof/'+key), 'Native joined representative body proof (not fully populated). Canonical dimensions; no variant service/electronics fit.')
 for key,base in [('split36','narrow36'),('original42','original42'),('extended54','extended54')]:
  id={'split36':'split36','original42':'split42','extended54':'split54'}[key];variant(id,split,key,sideproof(id,'split-family-slim-v2/split-proof/'+base,True),'Native independent closed split halves, straight zero-yaw finger layout and preserved thumb; representative cuts only, no covers/electronics.')
 # 289 compact provisional source isolated from canonical 322 narrow.
 id='joined-compact36-candidate';parts=[]
 for hand,base in [('left','joined-compact36/full-population-postfast/left'),('center','joined-compact36/full-population-flat/center'),('right','joined-compact36/full-population-postfast/right')]:
  s=asset(id+'-'+hand,f'{base}/{hand}-full-native-RAW.stl','case','native full key populated compact candidate; routing/M4/PCB service integration not final; center numerical near-sliver review',variants=(id,),frame='world',evidence=(base+'/progress.json',base+'/raw-strict.log','joined-compact36/proof-16.5/narrow36/proof.json'))
  parts.append({'asset':s,'hand':hand,'native_world':True,'explode_mm':[-25 if hand=='left' else 25 if hand=='right' else 0,0,0]})
 variant(id,combined,'narrow36',parts,'Isolated preferred compact 289mm candidate; not promoted canonical default. Full key cuts only, direct rear/hardware pending.')
 # Original42 current sources are explicitly independent subsystems, not safe to assemble mixed state.
 id='joined-original42';parts=[]
 for hand,src,proof,scope in [('left','porta-geometry/wiring-native/out/left-regular-thumb-stacked-miter.stl','porta-geometry/wiring-native/out/left-regular-thumb-stacked-miter-proof.json','left native regular+stacked thumb path, exact protected seat unchanged; controller/M4 and new authored tray pending'),('right','porta-geometry/wiring-native/out/right-regular-thumb-stacked-miter.stl','porta-geometry/wiring-native/out/right-regular-thumb-stacked-miter-proof.json','right native regular+stacked thumb path; source outboard slot/front groove and M4/controller pending'),('center','center-thumb-u/out/center-u-m4-thumb-RAW-CLEAN-REVIEW.stl','center-thumb-u/out/thumb-center-integration.json','center four U routes and battery M4 service candidate; direct joints not integrated')]:
  s=asset(id+'-'+hand,src,'case',scope,variants=(id,),frame='world',evidence=(proof, f'porta-geometry/wiring-native/out/{hand}-regular-thumb-stacked-miter-topology.json') if hand in ('left','right') else (proof,));parts.append({'asset':s,'hand':hand,'native_world':True,'explode_mm':[-25 if hand=='left' else 25 if hand=='right' else 0,0,0]})
 for part in parts:cat['gallery'][part['asset']]={'assets':[part['asset']],'scope':'Current independent native body subsystem. No compatible full assembly claimed.'}
 variant(id,joined,'original42',parts,'Latest independently valid subsystem stages are intentionally incompatible for a whole current assembly image. Use separate component gallery only until coordinated native side/joint/center integration.',False)
 # Actual native positive groups. These are displayed as review hardware, never exact OEM or mounted fit.
 def group(name,folder,manifest,role,scope,material_map=None,installed=False,evidence=(),variants=('global',)):
  f=r/folder/manifest
  if not f.is_file():cat['gallery'][name]={'missing_manifest':str(Path(folder)/manifest),'assets':[]};return []
  ids=[]
  for item in json.loads(f.read_text())['assets']:
   mat=item['material'];file=item['installed_file'] if installed else item['file'];id=name+'-'+mat
   ids.append(asset(id,folder+'/'+file,role,scope,variants,frame='world' if installed else 'local',color=item['rgb'],material=(material_map or {}).get(mat,'plastic'),evidence=(folder+'/'+manifest,*evidence)))
  cat['gallery'][name]={'scope':scope,'assets':ids};return ids
 for prof,path in [('standard','standard-cap-poles/standard-v22-transverse-direct.stl'),('saddle','saddle-cap/transverse-sphere/native-saddle-transverse.stl')]:
  id=asset('cap-'+prof,path,'keycap','actual native validated cap profile, nominal installed Z unverified',color=(222,204,168) if prof=='standard' else (208,153,80),status='verified-subsystem');cat['gallery']['cap-'+prof]={'assets':[id],'scope':'Native cap geometry only'}
 group('akko-v3','recovered-positive-hardware/out/mx-akko-pro-v3','mx-measured-manifest.json','switch','Actual independent native owner/manufacturer Akko V3 Pro positive, visible detail 8/10, provisional +5 caliper correction and unresolved physical fit; actual rigid 3.3mm stroke and raw pass',{'amber_clear':'transparent','metal':'metal','copper':'metal'},evidence=('recovered-positive-hardware/out/mx-akko-pro-v3/raw-topology.json','recovered-positive-hardware/out/mx-akko-pro-v3/stem-travel-housing-audit.json'))
 group('socket-v2','recovered-positive-hardware/out/socket-detail-v2','socket-detail-manifest.json','socket','Owner-measured native positive, physically aligned original/V9a collar zero but retained lower body unresolved. No knockout assumption.',{'metal':'metal','gold':'metal'},evidence=('recovered-positive-hardware/out/socket-detail-v2/raw-topology.json','recovered-positive-hardware/out/socket-detail-v2/physical-oriented-fit.json'))
 group('nrf-v2','recovered-positive-hardware/out/nrf-v2-refined','nrf-v2-manifest.json','nrf','Native representative nice!nano v2 manufacturer-photo detail, actual holder-aligned pose source world for original42 only, no exact OEM/electrical fit.',{'gold':'metal','metal':'metal','usb':'metal'},installed=True,variants=('joined-original42',))
 def single(name,path,role,scope,frame='world',color=(125,150,165),material='plastic',variants=('joined-original42',),evidence=(),status='review'):
  id=asset(name,path,role,scope,variants,frame,color,material,evidence,status);cat['gallery'][name]={'assets':[id],'scope':scope};return id
 single('m4-common-thread','joint-m4/direct-seam-study/common-m4-shcs/socket-head-illustrative-thread.stl','fastener','Actual native M4×8 SHCS detailed .7mm groove, true AF3 socket, not exact OEM thread tolerance; local bearing plane Z0/shank +Z',frame='local',color=(155,165,175),material='metal',variants=('global',),evidence=('joint-m4/direct-seam-study/common-m4-shcs/report.json',),status='verified-subsystem')
 ids=[]
 for name,co,mat in [('foil',(185,189,192),'metal'),('tape',(210,165,83),'plastic')]:
  ids.append(asset('eemb-'+name,'center-battery-m4-successor/out-measured-battery/'+name+'-world.step','battery','Actual measured EEMB native battery foil/tape world pose in original42 center; terminal/plug clearance pending, no chemistry/electrical claim',variants=('joined-original42',),frame='world',color=co,material=mat,evidence=('center-battery-m4-successor/out-measured-battery/measured-eemb.json','center-battery-m4-successor/out-measured-battery/measured-fit.json')))
 cat['gallery']['eemb-measured']={'assets':ids,'scope':'Native measured pack, no terminal route or physical certification'}
 single('nrf-holder','right-controller/positive-holder/out-v4-fit/nrf-holder-native-positioned.stl','holder','Native nRF holder deliberate fit-clearance variant; original42 source position, exact native local pocket fit, no purchased PCB',evidence=('right-controller/positive-holder/out-v4-fit/positive-holder-audit.json',))
 single('reset-holder','reset-hardware/out/reset-holder-installed.stl','holder','Actual native reset holder measured/source candidate, R6 lobe blend not reconstructed; no purchased switch envelope substituted',color=(119,210,205),evidence=('reset-hardware/out/reset-positive-audit.json',))
 for name,col in [('holder',(124,212,205)),('grip',(218,169,87))]:single('power-'+name,'power-holder/out/power-'+name+'-installed.stl','holder','Actual native source-positive power '+name+'; purchased slide switch not represented',color=col,evidence=('power-holder/out/power-assembly-audit.json',))
 single('battery-door-flush','center-battery-m4-successor/out-flush-door/door-flush-world.step','cover','Native 2mm flush battery door actual source pose, service fit candidate; later standard recess variant may supersede; REVIEW ONLY',color=(121,185,172),evidence=('center-battery-m4-successor/out-flush-door/door-flush-audit.json',),status='superseded')
 single('battery-door-standard','center-door-standard-recess/out/door-standard-world.step','cover','Latest native common Ø7.5 + .4 entry recess flush battery door. Actual service/driver/plate fit review, full integrated center pending',color=(121,185,172),evidence=('center-door-standard-recess/out/door-standard-audit.json',))
 single('battery-door-standard-seated-screw','center-door-standard-recess/out/door-standard-seated-screw-world.step','fastener','Actual native common M4×8 nominal seated world pose for standard battery door, local service fit only',color=(165,175,183),material='metal',evidence=('center-door-standard-recess/out/door-standard-audit.json',))
 for vid,base in [('joined-original42','broad-plate-standard-recess'),('joined-compact36-candidate','compact-broad-standard-recess')]:
  for n in (0,1):single(vid+f'-plate-{n}',f'{base}/out/plate-{n}-M4-service.step','plate','Native common M4 service plate source, actual previous socket fit, current whole assembly pending',variants=(vid,),color=(118,133,149),evidence=(base+'/out/service-aperture-proof.json',base+'/standard-fit/standard-recess-fit.json'))
  screw_files=sorted((r/base/'standard-fit').glob('*-common-M4.step'))
  screw_ids=[]
  for file in screw_files:
   name=vid+'-plate-'+file.stem
   screw_ids.append(asset(name,str(file.relative_to(r)),'fastener','Actual common M4 seated world pose for source standard plate proof. Previous native socket, final coordinated body integration pending.',variants=(vid,),frame='world',color=(165,175,183),material='metal',evidence=(base+'/standard-fit/standard-recess-fit.json',)))
  cat['gallery'][vid+'-actual-plate-fasteners']={'assets':screw_ids,'scope':'Actual seated source standard plate M4 hardware, independent proof only; not whole assembly fit.'}
 # Macro15 wire diagnostics: distinct comparison baseline and new candidate; no assembled hardware claim.
 single('macro15-owner-slack-review','macro15/narrow-merged/owner-slack-successor/case-RAW-REVIEW.stl','case','Prior owner markup pocket baseline for diagnostic comparison only, not current printing release.',variants=('macro15-review',),color=(130,156,164),evidence=('macro15/narrow-merged/owner-slack-successor/owner-slack-full-audit.json',))
 single('macro15-natural-manifold-review','macro15/narrow-merged/natural-manifold-successor/case-RAW-REVIEW.stl','case','Actual new native broad natural manifold candidate; strict raw one clean; support/final mating pending. No wire overlay.',variants=('macro15-review',),color=(130,156,164),evidence=('macro15/narrow-merged/natural-manifold-successor/natural-manifold-full.json',))
 # Explicit missing per-variant hardware, never substitution.
 for k,v in cat['variants'].items():
  v['review_hardware_slots']={'caps':'nominal source key positions; optional layout review only','switches':'actual native positive; assumed install pose conflicts, do not include unless explicit future fit report','sockets':'actual native positive collar aligns but body unresolved','service_plates':'variant-specific native review gallery only where registered','controller':'variant-specific actual physical path not yet integrated','reset_switch':'missing actual purchased tactile positive; no placeholder','power_switch':'missing actual purchased positive; no placeholder','fasteners':'local detailed native M4 gallery; no full variant-specific station placement yet','battery':'actual measured EEMB original-specific review only','wiring':'source native channels in latest body proofs; not full electrical net assignment'}
 args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(cat,indent=2)+'\n');print('pinned',len(cat['assets']),'assets',len(cat['variants']),'variants',sum(1 for x in cat['assets'].values() if x['source'].get('missing')),'missing source (never substituted)')
if __name__=='__main__':main()
