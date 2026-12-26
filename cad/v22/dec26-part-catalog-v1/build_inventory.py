"""Initial, deliberate registry allocation; never run this to auto-renumber an evolved catalog."""
import argparse, hashlib, json, subprocess, sys, tempfile, pathlib, importlib.util
P=pathlib.Path
COMMIT='484d37e57f3d0302bd72400d0db6d11a02182f05'
GALLERY='aee7c4626b2fb5426d5a80047b5ee264cae0cdaf'
REPO='WaylonWalker/zmk-config-42block'
parser=argparse.ArgumentParser()
parser.add_argument('--repo',type=P,required=True); parser.add_argument('--out',type=P,default=P(__file__).parent)
a=parser.parse_args();a.out.mkdir(exist_ok=True,parents=True)
def git(*args):return subprocess.check_output(['git','-C',str(a.repo),*args])
def read(c,p):return git('show',c+':'+p)
def j(c,p):return json.loads(read(c,p))
def path(s):return s if s.startswith('cad/') else 'cad/v22/'+s
def ref(s,output,commit=COMMIT):return dict(commit=commit,path=path(s),output=output,object_sha=git('rev-parse',commit+':'+path(s)).decode().strip())
def proof(s,scope):return dict(kind='source_audit',**ref(s,None),scope=scope)
def part(n,name,cat,variant,hand,src,out,status='source_defined',evidence=(),**extra):
    pn=f'TMK-{n:04d}'
    return dict(part_number=pn,revision='R01',name=name,category=cat,variant=variant,hand=hand,geometry_key=f'{variant}:{out}',source=ref(src,out),status=status,label=dict(text=pn+' R01',status='required_unimplemented',placement=None),release=False,evidence=list(evidence),**extra)
parts=[]
def add(*args,**kw):parts.append(part(*args,**kw))
# Preserve exact gallery manifest, run, native raw role and PNG digest. Use existing validator.
index=j(GALLERY,'index.json')
with tempfile.TemporaryDirectory() as d:
    d=P(d)
    for f in ['variants.py','publish_gallery.py']:
        (d/f).write_bytes(read(COMMIT,'cad/v22/native-gallery-ci/'+f))
    sys.path.insert(0,str(d))
    import publish_gallery as pg
    for key,m in index['variants'].items():
        pg.valid_manifest(m)
        assert j(GALLERY,key+'/manifest.json')==m
        for typ,x in m['images'].items():
            raw=read(GALLERY,key+'/'+x['name']);assert len(raw)==x['bytes'] and hashlib.sha256(raw).hexdigest()==x['sha256']
        # validate downloaded PNG bytes separately without a CAD replay.
        with tempfile.TemporaryDirectory() as q:
            q=P(q)
            for typ,x in m['images'].items():(q/x['name']).write_bytes(read(GALLERY,key+'/'+x['name']))
            pg.validate_images(q,m)
def gallery_ev(key,hand):
    m=index['variants'][key]
    x=m['images']['iso']
    return dict(kind='validated_gallery_render',commit=GALLERY,path=key+'/iso.png',manifest_path=key+'/manifest.json',source_commit=m['source_sha'],run_id=m['run_id'],artifact_name=m['artifact_name'],scope=m['caption'],mesh=m['meshes'][hand]['mesh'],sha256=x['sha256'],preview_url=f'https://github.com/{REPO}/blob/{GALLERY}/{key}/iso.png',download_url=None,download_lifecycle='not_verified',label_bearing=False)
variants=[
(1001,'joined42','Porta John joined 42','native-proof-ci','full-lower'),
(1011,'joined36-wide','Porta John joined wide36 (360mm)','dec26-wide36-full-native-2mm','full'),
(1021,'joined36-narrow','Porta John joined narrow36 (322mm)','dec26-joined-family-full-source-ci','full-lower'),
(1031,'joined36-compact','Porta John joined compact36 (289mm)','dec26-compact-full-source-ci','full-lower'),
(1041,'joined54','Porta John joined 54','dec26-joined-family-full-source-ci','representative'),
(1051,'split36','Porta John standalone split 36','dec26-split-full-source-ci','representative'),
(1061,'split42','Porta John standalone split 42','dec26-split-full-source-ci','representative'),
(1071,'split54','Porta John standalone split 54','dec26-split-full-source-ci','representative')]
for n,key,title,src,scope in variants:
    for i,h in enumerate(index['variants'][key]['meshes']):
        # hand order is explicit, never index-dependent
        i={'left':0,'right':1,'center':2}[h]
        ev=[gallery_ev(key,h)]
        if key=='joined36-wide':ev.append(proof(src+'/audits/integrated/'+h+'/independent-raw.json','actual later full native socket-mated body; gallery image is earlier representative, not exact later revision'))
        add(n+i,title+' '+h,'case',key,h,src,h,'representative_only' if scope=='representative' else 'prototype_verified',ev)
def basic(n,name,cat,variant,source,output,status='source_defined',audit=None,hand=None):
    add(n,name,cat,variant,hand,source,output,status,[proof(audit,'native engineering review; historical unmarked output') ] if audit else [])
basic(1101,'Macro15 body','case','macro15','dec26-macro15-latest-cold-source/latest_cold.py','body')
basic(1111,'Macro9 wireless upper key slab','case','macro9-wireless','dec26-macro9-compact-wireless-modular/source/compact_wireless_modular.py','upper','prototype_verified','dec26-macro9-compact-wireless-modular/audit/modular-native-fit-audit.json')
basic(1112,'Macro9 wireless lower electronics body','case','macro9-wireless','dec26-macro9-compact-wireless-modular/source/compact_wireless_modular.py','lower','prototype_verified','dec26-macro9-compact-wireless-modular/audit/modular-native-fit-audit.json')
basic(1121,'Macro9 compact USB housing','case','macro9-usb','dec26-macro9-compact-usb-housing/source/compact_usb_housing.py','housing','prototype_verified','dec26-macro9-compact-usb-housing/audit/compact-usb-housing-audit.json')
for n,key,src in [(2001,'joined42','dec26-broad-plate-standard-recess/broad_m4.py'),(2011,'joined36-wide','dec26-wide36-full-native-2mm/plate-source/wide36_two_mm_plate.py'),(2031,'joined36-compact','dec26-compact-broad-standard-recess/broad_m4.py')]:
    for i in range(2):basic(n+i,f'{key} service plate {i}','service_plate',key,src,f'plate-{i}', 'prototype_verified')
basic(2050,'Porta John standard battery door','door','porta-standard','dec26-center-door-standard-recess','battery-door','prototype_verified')
basic(2051,'Macro15 battery service door','door','macro15','dec26-macro15-latest-cold-source/hardware/door_m4.py','door')
basic(2061,'Macro9 wireless service plate','service_plate','macro9-wireless','dec26-macro9-compact-wireless-service/source/compact_wireless_service_plate.py','plate','prototype_verified','dec26-macro9-compact-wireless-service/audit/actual-modular-service-plate-audit.json')
basic(2062,'Macro9 wireless insulating barrier','service_plate','macro9-wireless','dec26-macro9-compact-wireless-modular/source/compact_wireless_modular.py','barrier','prototype_verified','dec26-macro9-compact-wireless-modular/audit/modular-native-fit-audit.json')
for i,sk in enumerate([57,66,67,68,73]):
    basic(2101+i,f'Porta John removable source access plug Sketch{sk}','service_plate','joined42', 'dec26-center-source-access' if sk==67 else 'dec26-source-access-plugs-support/build_tools.py',f'plug-{sk}','prototype_verified')
for n,name,src,out in [
(3001,'Porta John nRF holder','dec26-hardware-family-review/right-controller-positive','nrf-holder'),
(3002,'Porta John reset holder','dec26-hardware-family-review/reset-positive','reset-holder'),
(3003,'Porta John power holder','dec25-rim-power/power-holder/power_holder.py','power-holder'),
(3004,'Porta John power grip','dec25-rim-power/power-holder/power_holder.py','grip'),
(3011,'nRF socket sled core','dec26-nrf-four-strip-sled/socket_sled_native_v3_core.py','core'),
(3012,'nRF socket sled keeper','dec26-nrf-four-strip-sled/keeper_motion_v2.py','keeper'),
(3021,'Macro15 removable electronics sled','dec26-macro15-removable-sled-power-reset','sled')]:
    basic(n,name,'holder','porta' if n<3010 else 'nrf-sled' if n<3020 else 'macro15',src,out)
for i,row in enumerate(j(COMMIT,'cad/v22/dec26-native-tilt-angle-family/audit/angle-family-summary.json')):
    n=4001+i;tag=row['tag'];model=row['model'];state='prototype_verified' if row['disposition']=='physical-review candidate' else 'retired'
    basic(n,f'{model} tilt wedge {tag}','tilt',model,'dec26-native-tilt-angle-family/source/build_wedge_family.py','wedge-'+tag,state,'dec26-native-tilt-angle-family/audit/angle-family-summary.json')
basic(5001,'Blank standard keycap','keycap','blank-standard','dec25-followup/standard-cap-transverse/standard_shell_v22_transverse.py','cap','prototype_verified')
basic(5002,'Blank saddle keycap','keycap','blank-saddle','dec25-swarm/saddle-v23/saddle_r6_v23.py','cap','prototype_verified')
# Explicit stable set position, one ID per profile+legend style/firmware position. Inlay color masks are controlled
# canonical subparts co-printed in the cap, never falsely represented as independently labeled tiny lettering.
legend=j(COMMIT,'cad/v22/dec26-keycap-legend-proofs/legends-map.json')['entries']
override8={r['position'] for r in legend if any(l['printed'] in {'Bksp','Backspace','Tab','LAlt','RAlt','L Alt','R Alt','Alt','Esc','Escape'} for l in r['layers'])}
override12={0,11,12,17,18,19,24,36,37,38,39,41}
for row in legend:
    pos=row['position']; profile=row['profile']; labels=[r['printed'] for r in row['layers']]
    for offset,style,src,subset in [(5100,'jost-text','dec26-jost-native-legend/native_legend_inlay_cached.py',set(range(42))),(5200,'jost-icon8','dec26-native-icon-legends/native_legend_icons.py',override8),(5300,'jost-extended','dec26-native-icon-legends-extended/native_legend_icons_extended.py',override12)]:
        if pos not in subset:continue
        add(offset+pos,f'{profile} cap {pos:02d}: '+ ' / '.join(v for v in labels if v), 'keycap',style,row['hand'],src,f'position-{pos:02d}', 'source_defined',canonical_subparts=['cap-body','ivory-layer0','teal-layer1','amber-layer2'],subpart_policy='inlays co-print as canonical material components; standalone handled parts need separate readable ID or labeled carrier',firmware_position=pos,legend_layers=labels)
for n,name,src,out in [(8001,'Porta right lightweight main nRF support','dec26-minimal-nrf-support-pair-final/build_pair.py','main'),(8002,'Porta right lightweight lower trim support','dec26-minimal-nrf-support-pair-final/build_pair.py','lower'),(8003,'Historical original right Sketch90 support core','dec26-source-access-plugs-support/build_tools.py','sketch90'),(8004,'Historical original right Sketch84 support core','dec26-source-access-plugs-support/build_tools.py','sketch84'),(8011,'Macro15 battery removable support','dec26-macro15-clean-ledge-print-supports','battery-support'),(8012,'Macro15 nRF removable support','dec26-macro15-clean-ledge-print-supports','nrf-support')]:
    basic(n,name,'support','porta' if n<8010 else 'macro15',src,out,'prototype_verified')
for n,name,src,out in [(9001,'V2 .25 center','dec26-draw-in-coupon','center-.25'),(9002,'V2 .25 side','dec26-draw-in-coupon','side-.25'),(9003,'V2 .15 center','dec26-draw-in-coupon','center-.15'),(9004,'V2 .15 side','dec26-draw-in-coupon','side-.15'),(9005,'V3 nominal .25 center','dec26-determinate-alignment-coupon/determinate.py','center-.25'),(9006,'V3 nominal .25 side','dec26-determinate-alignment-coupon/determinate.py','side-.25'),(9007,'V3 optional +.10 tuning center','dec26-determinate-alignment-coupon/determinate.py','center-tuning'),(9008,'Common M4 plate station sample','dec26-physical-calibration-kit/m4_plate_minimum_coupon.py','plate'),(9009,'Common M4 case station sample','dec26-physical-calibration-kit/m4_plate_minimum_coupon.py','case'),(9010,'MX production V9a coupon','dec26-physical-calibration-kit/mx_production_coupon.py','coupon'),(9011,'Removable support gap .15 roof','dec26-physical-calibration-kit/support_gap_coupons.py','roof-.15'),(9012,'Removable support gap .15 rail','dec26-physical-calibration-kit/support_gap_coupons.py','rail-.15'),(9013,'Removable support gap .20 roof','dec26-physical-calibration-kit/support_gap_coupons.py','roof-.20'),(9014,'Removable support gap .20 rail','dec26-physical-calibration-kit/support_gap_coupons.py','rail-.20'),(9015,'Removable support gap .25 roof','dec26-physical-calibration-kit/support_gap_coupons.py','roof-.25'),(9016,'Removable support gap .25 rail','dec26-physical-calibration-kit/support_gap_coupons.py','rail-.25'),(9017,'Front direct lap center coupon','dec26-physical-calibration-kit/front_lap_current_coupon.py','center'),(9018,'Front direct lap side coupon','dec26-physical-calibration-kit/front_lap_current_coupon.py','side'),(9021,'Macro15 two-key diode coupon','dec26-macro15-two-key-diode-coupon/source/two_key_diode_coupon.py','coupon'),(9022,'Macro15 plate recess fit coupon','dec26-macro15-plate-recess-coupon/source/plate_recess_fit_coupon.py','coupon'),(9023,'Macro15 row mouth fit coupon','dec26-macro15-row-mouth-final/source/row_mouth_fit_coupon.py','coupon'),(9024,'nRF header physical fit coupon','dec26-nrf-four-strip-sled/header_physical_fit_coupon.py','coupon'),(9025,'R1 row corner coupon','dec26-row-corner-R1/source/build_coupon.py','coupon'),(9026,'Threaded column coupon','dec26-threaded-column-coupon/source/build_threaded_coupon.py','coupon')]:
    basic(n,name,'coupon','calibration-'+str(n),src,out)
# Original three-profile tapered rail source: identical side is one geometric part.
for n,v,label in [(9031,.15,'tight'),(9032,.25,'standard'),(9033,.35,'loose')]:
    basic(n,f'Original tapered M4 {label} center {v:.2f}mm','coupon','m4-taper-original','dec26-front-taper-fit-coupon/front_vertical_taper_fit_coupon.py',f'center-{v:.2f}','prototype_verified','dec26-front-taper-fit-coupon/STATUS.md')
basic(9034,'Original tapered M4 common side','coupon','m4-taper-original','dec26-front-taper-fit-coupon/front_vertical_taper_fit_coupon.py','side-common','prototype_verified','dec26-front-taper-fit-coupon/STATUS.md')
# source-specific fit groups; actual numeric interface, no global clearance assumption
fit_groups=[]
def fit_group(name,interface,dimension,profiles,source,selection):
    fit_groups.append(dict(fit_family=name,matched_interface=interface,nominal_clearance_dimension=dimension,unit='mm',profiles=[dict(fit_profile=label,nominal_clearance_value=value,calibration_coupon_ids=[f'TMK-{n:04d}' for n in ids],physical_status='pending',render_status='missing') for label,value,ids in profiles],source=ref(source,None),selection_instruction=selection))
    for label,value,ids in profiles:
        for n in ids:
            r=next(r for r in parts if r['part_number']==f'TMK-{n:04d}')
            r.setdefault('fit_memberships',[]).append(dict(fit_family=name,fit_profile=label,nominal_clearance_dimension=dimension,nominal_clearance_value=value,unit='mm',matched_interface=interface,calibration_coupon_ids=[f'TMK-{i:04d}' for i in ids],physical_status='pending',selection_instruction=selection))
fit_group('m4-taper-original','original global-X tapered rail receiver','receiving clearance', [('tight',.15,[9031,9034]),('standard',.25,[9032,9034]),('loose',.35,[9033,9034])],'dec26-front-taper-fit-coupon/README.md','Print .25 first using production filament/profile, then .15 if too loose or .35 if too tight; measure flushness/rock, do not force. Common side identical; no assumption for V2/V3.')
fit_group('m4-draw-in-v2','45-degree V2 receiving joint','receiving clearance',[('tight',.15,[9003,9004]),('standard',.25,[9001,9002])],'dec26-draw-in-coupon/README.md','Start .25 then .15 if loose. No authored .35 member in V2; do not substitute earlier taper.')
fit_group('m4-determinate-v3','V3 localized determinate joint','nominal receiving clearance',[('standard',.25,[9005,9006]),('tuning',.25,[9007,9006])],'dec26-determinate-alignment-coupon/README.md','Start nominal pair; optional +.10mm extra X/Z tuning stock only for measurement/filing, not extra clearance. No authored tight/loose V3 yet.')
fit_group('support-roof-gap','removable support rail to roof','vertical roof gap',[('tight',.15,[9011,9012]),('standard',.20,[9013,9014]),('loose',.25,[9015,9016])],'dec26-physical-calibration-kit/PRINT-AND-TEST.md','Print .20 first; check layer quantization, release and roof sag. Compare .15/.25 only with distinct actual slicer gap.')
for r in parts:
    fs=r.get('fit_memberships',[])
    r['fit_family']=fs[0]['fit_family'] if fs else None
    r['fit_profile']=fs[0]['fit_profile'] if len(fs)==1 else ('shared' if fs else None)
    r['nominal_clearance_dimension']=fs[0]['nominal_clearance_dimension'] if len(fs)==1 else None
    r['nominal_clearance_value']=fs[0]['nominal_clearance_value'] if len(fs)==1 else None
    r['clearance_unit']='mm' if len(fs)==1 else None
    r['matched_interface']=fs[0]['matched_interface'] if fs else None
    r['calibration_coupon_ids']=sorted({i for f in fs for i in f['calibration_coupon_ids']})
    r['physical_status']='pending'
    if len(fs)==1:r['label']['fit_text']=f"{fs[0]['fit_profile'].upper()} {fs[0]['nominal_clearance_value']:.2f} mm"
    elif fs:r['label']['fit_text']='COMMON SIDE' 
    r['current_native_assets']=None
    r['active']=r['status']!='retired'
# purchased components, source models are clearance models only and do not imply OEM exactness.
purchased=[dict(name=n,vendor=v,sku=s,printed_label=False,source=ref(p,None)) for n,v,s,p in [
('MX switch','Akko','Cream V3 Pro','dec26-akko-cream-v3-pro-positive'),
('MX hot-swap socket','Durock',None,'dec26-measured-socket'),
('nRF controller','nice!nano','v2','dec26-nrf-reference13'),
('LiPo pouch','EEMB',None,'dec26-measured-eemb'),
('M4×8 SHCS',None,None,'dec26-common-native-m4'),
('M4 heat-set insert OD6.3×4 nominal',None,None,'dec26-common-native-m4'),
('Slide switch','Chanzon',None,'cad/hardware/native/chanzon-slide-switch.sculta'),
('Reset button','Chanzon',None,'cad/hardware/native/chanzon-reset-button.sculta')]]
parts.sort(key=lambda x:x['part_number'])
doc=dict(schema_version=1,registry='TickleMyKeys',source_repository=REPO,inventory_commit=COMMIT,gallery_commit=GALLERY,parts=parts,fit_groups=fit_groups,purchased_components=purchased,limitations=['Initial catalog allocation, no R01 label-bearing successor generated or released.','Historical geometry evidence describes unmarked prototypes, not labeled revisions.','Source output is a logical part role, not an assumed filename. Tree-level source references require exact build output resolution before labeled export.','Inventory covers current product families and selected extant proof coupons; additional experimental/historical outputs must be classified before a release. No private personal Mac assets.'])
(a.out/'catalog.json').write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n')
print(len(parts),'printed records',len(purchased),'purchased; actual gallery image hashes and manifest scope validated')
