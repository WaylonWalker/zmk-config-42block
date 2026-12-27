"""Pure metadata selector for ONE source-native nRF port. No CAD, cutout or PCB."""
from pathlib import Path
import json,hashlib,argparse,re,math
P=Path; BASE=P(__file__).resolve().parent
BASE_REF='a9865cd4f59451c70fafc9dae446404912346128'
HISTORY={
 'joined42':('joined42-envelope-history.json','2dcddda85c93c46750a245bf6992c0afeb8da2a5'),
 'joined36-compact':('compact289-front-pocket-history.json','621624211d208da632536fbf5e38c97446cb5cd8')}
POS={'right-outer':'original-right','left-outer':'left-rotated','front-right':'front-right-palm','front-left':'front-left-palm','rear-right':'rear-right','rear-left':'rear-left','rear-center':'rear-center','front-center':'front-center'}
ANGLES={'right':0,'left':180,'rear':90,'front':-90}
VARIANTS=('joined42','joined36-wide','joined36-narrow','joined36-compact','joined54','split36','split42','split54','macro15','macro9-usb','macro9-wireless')
CASE_PARTS={
 'joined42':('TMK-1001','TMK-1002','TMK-1003'),'joined36-wide':('TMK-1011','TMK-1012','TMK-1013'),
 'joined36-narrow':('TMK-1021','TMK-1022','TMK-1023'),'joined36-compact':('TMK-1031','TMK-1032','TMK-1033'),
 'joined54':('TMK-1041','TMK-1042','TMK-1043'),'split36':('TMK-1051','TMK-1052'),'split42':('TMK-1061','TMK-1062'),
 'split54':('TMK-1071','TMK-1072'),'macro15':('TMK-1101',),'macro9-wireless':('TMK-1111','TMK-1112'),'macro9-usb':('TMK-1121',)}
def check(x,m):
 if not x:raise ValueError(m)
def pairs(rows):
 d={}
 for k,v in rows:check(k not in d,'duplicate JSON key '+k);d[k]=v
 return d
def read(p):return json.loads(p.read_bytes(),object_pairs_hook=pairs)
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def history(variant):
 name,pin=HISTORY[variant];b=(BASE/'evidence'/name).read_bytes()
 check(blob(b)==pin,'historical source audit bytes changed')
 return json.loads(b,object_pairs_hook=pairs),pin,hashlib.sha256(b).hexdigest()
def validate(c):
 check(isinstance(c,dict) and set(c)=={'schema_version','variant','controller','location','case_strategy','intent'},'unknown or missing fields; single location only')
 check(type(c['schema_version'])is int and c['schema_version']==1 and c['variant'] in VARIANTS,'invalid variant/schema')
 check(c['controller']=='single_nrf_sled' and c['intent']=='mechanical_review_only','no dual ports, electronics or production mode')
 check(c['case_strategy']=='single_opening','blank plugs are future native work; no multiple openings admitted')
 check(type(c['location'])is str and c['location'] in ('source-default',*POS),'unsupported explicit edge; top/bottom are labels, not Z faces')
 return c
def row_clear(r):
 check(type(r['required_outside_stock_mm3']) in (int,float) and math.isfinite(r['required_outside_stock_mm3']),'bad stock result')
 check(isinstance(r['key_bbox_overlaps'],list) and len(r['center_hardware_overlaps_mm3'])==3,'bad guard result')
 return abs(r['required_outside_stock_mm3'])<1e-6 and not r['key_bbox_overlaps'] and all(type(x) in (int,float) and math.isfinite(x) and abs(x)<1e-6 for x in r['center_hardware_overlaps_mm3'])
def records(variant):
 check(variant in VARIANTS,'invalid variant')
 rows={}
 if variant=='joined42':
  d,pin,h=history(variant);by={x['name']:x for x in d['rows']}
  check(set(by)==set(POS.values()),'historical placement inventory changed')
  for k,v in POS.items():
   r=by[v];clear=row_clear(r);edge=r['edge'];side=r['side']
   rows[k]=dict(id=k,edge=edge,hand=side,pose=dict(translation_mm=r['translation_mm'],rotation_z_deg=ANGLES[edge]),geometry_status='original_right_static_native_holder_review' if k=='right-outer'else 'historical_bounded_screen_clear'if clear else 'historical_bounded_screen_rejected',
    selectable_review=clear,native_preflight_available=clear,historical_original_holder_integrated=(k=='right-outer'),full_case_hardware_integrated=False,scope=d['status'],evidence={'git_blob_sha':pin,'sha256':h,'row':r},physical_fit_verified=False)
 elif variant=='joined36-compact':
  d,pin,h=history(variant);check(d['candidate_d_mm']==16.5 and d['width_mm']==289 and abs(d['nrf_front_pocket_whole_stock_mm3']-d['nrf_front_pocket_in_right_mm3'])<1e-6 and abs(d['front_pocket_center_hardware_overlap_mm3'])<1e-6 and not d['front_pocket_full_switch_overlap'],'compact historical screen mismatch')
  # Exact source stock parameters: 135-19-16.5, -48-60. This is isolated
  # compact candidate evidence; original42 native preflight adapter not reused.
  rows['front-right']=dict(id='front-right',edge='front',hand='right',pose=dict(translation_mm=[99.5,-108,0],rotation_z_deg=-90),geometry_status='isolated_compact_front_pocket_screen_clear',selectable_review=True,native_preflight_available=False,historical_original_holder_integrated=False,full_case_hardware_integrated=False,scope='native stock/right source and exact key/center common only; isolated compact candidate, full retained body/controller/service integration pending',evidence=dict(git_blob_sha=pin,sha256=h,row=d),physical_fit_verified=False)
 for k in POS:
  if k not in rows:
   rows[k]=dict(id=k,geometry_status='variant_not_screened',selectable_review=False,native_preflight_available=False,historical_original_holder_integrated=False,full_case_hardware_integrated=False,pose=None,physical_fit_verified=False,scope='No location-specific native proof for this variant. Do not reuse 42 placement.')
 return rows
def catalog_refs(variant):
 result=[dict(part_number=p,revision='R01',role='existing controlled case record; do not infer new opening geometry')for p in CASE_PARTS.get(variant,())]
 if variant.startswith('joined'):
  result += [dict(part_number=p,revision='R01',role=role)for p,role in [('TMK-3001','native holder source benchmark'),('TMK-3011','removable sled core candidate'),('TMK-3012','sled keeper candidate'),('TMK-9024','header physical calibration coupon')]]
 if variant=='macro15':result += [dict(part_number=p,revision='R01',role=role)for p,role in [('TMK-3021','Macro15 electronics sled candidate'),('TMK-3011','removable sled core candidate'),('TMK-3012','sled keeper candidate'),('TMK-9024','header physical calibration coupon')]]
 return dict(existing_controlled_references=result,new_cartridge_and_blank=dict(part_number=None,revision=None,status='unallocated_native_design_pending'),case_location_successor=dict(part_number=None,revision=None,status='distinct candidate identity/revision requires catalog review'),release=False)
def describe(variant):
 return dict(variant=variant,source_ref=BASE_REF,default='source-default',locations=list(records(variant).values()),catalog=catalog_refs(variant),blank_strategy='not admitted; separate keyed blank/case proof pending',physical_release=False)
def resolve(c):
 validate(c);variant=c['variant'];choice=c['location'];r=records(variant)
 if choice=='source-default':
  if variant=='joined42':
   selected=r['right-outer'];status='preserve_original_case_no_cut'
  else:
   selected=None;status='preserve_existing_variant_source_no_new_location'
 elif choice not in r or not r[choice]['selectable_review']:
  raise ValueError('location not admitted for mechanical review: '+choice+' / '+variant+'; '+r[choice]['geometry_status'])
 else:
  selected=r[choice];status='review_only_no_case_cut'
  if variant=='joined42' and choice=='right-outer':status='preserve_original_case_no_cut'
 return dict(schema_version=1,request=c,source_ref=BASE_REF,status=status,selected_location=selected,source_default_unchanged=choice=='source-default' or status=='preserve_original_case_no_cut',native_geometry_generated=False,physical_release=False,controller_count_requested=None if variant.startswith('split') else 1,case_opening_count_requested=None if variant.startswith('split') else 1,port_count_per_controller=1,catalog=catalog_refs(variant),
   next_gate='selected pose exact native stock/full negative/actual center and new service/mate guard replay; no case cut' if status=='review_only_no_case_cut'else 'retain existing source case and controller; no new opening')
def main():
 a=argparse.ArgumentParser(description=__doc__);g=a.add_mutually_exclusive_group(required=True);g.add_argument('--list',choices=VARIANTS);g.add_argument('--config',type=P);u=a.parse_args();d=describe(u.list)if u.list else resolve(read(u.config));print(json.dumps(d,indent=2,sort_keys=True))
if __name__=='__main__':main()
