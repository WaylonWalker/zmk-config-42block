"""Bounded structural four-station measured6 feasibility and isolated coupon.
World-bay source variant, exact reviewed four-station guards before cut. No service changes.
"""
import argparse,hashlib,json,math,sys
from pathlib import Path
from dataclasses import replace
import cadquery as cq
V=cq.Vector
P=argparse.ArgumentParser()
P.add_argument('--source',type=Path,required=True);P.add_argument('--lower',type=Path,required=True);P.add_argument('--upper',type=Path,required=True);P.add_argument('--wire-source',type=Path,required=True);P.add_argument('--hardware',type=Path,required=True);P.add_argument('--out',type=Path,required=True);a=P.parse_args();O=a.out;O.mkdir(exist_ok=True)
sys.path[:0]=[str(a.source),str(a.wire_source)]
from door_m4 import Battery,Hardware,screw
from plate_m4_recess import PlateRecess,plate_m4_recess
from pilot_roof_native import roof_tip_tool
from raw_mesh_audit_vector import audit
from wire_exit import build as wire_exit
b=Battery();h=Hardware();XYS=[(-38,34),(38,34),(-10,-35),(38,-34)];SERV=[(9,-31.5),(9,33.5),(-34,14),(40,-10),(40,10)]
SEAM=11.;SEAT=7.;START=11.;LENGTH=6.;STRAIGHT=17.5;APEX=20.25;PILOT_R=2.8;TIP=.05;E45=2.30;SHELL=1.6
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def valid(q,n):assert q.isValid() and len(q.Solids())==1,(n,q.isValid(),len(q.Solids()));return q
def vol(q):return sum(s.Volume(1e-7)for s in q.Solids())
def bbox(q):q=q.BoundingBox();return [q.xmin,q.xmax,q.ymin,q.ymax,q.zmin,q.zmax]
def overlap(a,b):
    if not a.Solids() or not b.Solids():return 0
    x,y=a.BoundingBox(),b.BoundingBox()
    if x.xmax<y.xmin or y.xmax<x.xmin or x.ymax<y.ymin or y.ymax<x.ymin or x.zmax<y.zmin or y.zmax<x.zmin:return 0
    return vol(a.intersect(b))
def cyl(r,z0,z1):return cq.Solid.makeCylinder(r,z1-z0,V(0,0,z0))
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def profile(r,z0,z1,tip=TIP):
    return valid(cq.Workplane('XZ').polyline([(0,z0),(r,z0),(r,z1),(tip,z1+r-tip),(0,z1+r-tip)]).close().revolve(360,(0,0),(0,1)).val(),'native 45 degree pilot')
def stock(w,d,z0,z1):
    x=w/2;y=d/2;k=2.
    return cq.Workplane('XY').polyline([(-x+k,-y),(x-k,-y),(x,-y+k),(x,y-k),(x-k,y),(-x+k,y),(-x,y-k),(-x,-y+k)]).close().extrude(z1-z0).val().translate((0,0,z0))
def pos(q,xy):return q.translate((xy[0],xy[1],0))
def source(p,hsh):
    assert sha(p)==hsh,(p.name,sha(p),hsh)
    return cq.importers.importStep(str(p)).val()
lf=a.lower/'lower-capture.step';uf=a.upper/'upper-world-bay.step';mf=a.hardware/'measured-maximum-envelope.step'
L=source(lf,'5f6c47bc03b71c5c886ae387b97e7959b13ce67241d2d71bd2950165a15c46bb')
U=source(uf,'1e9abc9ec270aabad1375e8ab9274793933b4318d446fe6ecc1d2d18b3650fa6')
M=source(mf,'9c34b25fa8053520d50b210c5aa5697810f879989f3899314eda1b35af9778d6').translate((0,0,START))
assert abs(M.BoundingBox().xlen-6.01)<1e-6 and abs(M.BoundingBox().zlen-6)<1e-6
wire=wire_exit()
keys=[(x,y)for x in [-10,9,28]for y in [-19,0,19]]
wires=[wire.translate((x,y,SEAM))for x,y in keys]
marks=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,13.2))for x,y in keys]
pilot=profile(PILOT_R,10.9,STRAIGHT)
pilot4=profile(PILOT_R,10.9,15.5)
assert abs(pilot.BoundingBox().zmax-APEX)<1e-6
# As source, protect old 12mm diameter structural stock in original volume.
# Extended 45-degree parallel guard uses radius2.8+2.30, >1.6mm roof normal.
old_upper=cyl(6,SEAM,18.3)
new_upper=profile(PILOT_R+E45,SEAM,STRAIGHT)
head_tool=plate_m4_recess(PlateRecess(plate_bottom=0,seat_z=SEAT,boss_top=SEAM),(0,0))
old_lower=cyl(6,0,SEAM).cut(head_tool).clean()
driver=cyl(3.6,0,SEAT)
head_guard=cyl(3.61,SEAT-4,SEAT).fuse(cyl(2.,SEAT,SEAT+8)).clean()
def screw_at(length):return screw(b,replace(h,seat_z=SEAT,screw_length=length)).translate((0,-b.screw_y,0))
s8=screw_at(8)
into_upper=pilot.intersect(box(-20,20,-20,20,SEAM,29))
services=[pos(roof_tip_tool(b,h).translate((0,-b.screw_y,0)),xy)for xy in SERV]
fixtures={}
for name in ['pack-clearance','terminal-guard','reference-sled-frame','reference-board-moving','power-holder','power-grip','bottom-cover','battery-door']:
    fixtures[name]=cq.importers.importStep(str(a.lower/(name+'.step'))).val()
r={'scope':'exact reviewed four hidden pilot guards on actual world BAY upper; no service station or closure change, no assembly release','source_hashes':{f.name:sha(f)for f in [lf,uf,mf]},'source_witness_sha256':sha(a.wire_source/'wire_exit.py'),'dimensions':dict(M4x8=True,seat_z=SEAT,head_bottom_z=SEAT-4,screw_tip_z=SEAT+8,insert_start=START,insert_end=START+LENGTH,straight_end=STRAIGHT,apex_z=APEX,guard_apex_z=STRAIGHT+PILOT_R+E45-TIP,radial_guard_mm=E45,normal_roof_guard_mm=E45/math.sqrt(2),nominal_engagement_mm=4,measured_OD=6.01,lead_diameter_probable=5.16),'stations':[]}
def save(): (O/'audit.json').write_text(json.dumps(r,indent=2))
# Exact immutable original bay checkpoint and actual raw reload gate, before all guards.
from serial_ops import cut as native_cut,intersect as native_common
prior=json.loads((a.upper/'world-bay-audit.json').read_text());manifest=json.loads((a.upper/'manifest.json').read_text())
assert prior['status']=='native world + original bay digital geometry PASS; pilot/closure/mating and print release pending'
assert cq.__version__=='2.7.0'
assert sha(uf)==prior['bay']['step_sha256']
oldraw=a.upper/'upper-world-bay-PRINT-RAW-REVIEW.stl';assert sha(oldraw)==prior['raw']['sha256']
raw0=audit(oldraw);assert raw0['topology_pass'] and raw0['triangles']==prior['raw']['triangles']
hashes={}
for f in a.source.glob('*.py'):
 k='swarm/negative-refinement/v9-final-checkpoint/'+f.name
 if k in manifest['source_sha256']:
    assert sha(f)==manifest['source_sha256'][k]==prior['source_hashes'][f.name];hashes[f.name]=sha(f)
assert len(hashes)==9
nf=a.upper/'fresh-negative.step';assert sha(nf)==prior['preflight']['input_cutter_sha256']==manifest['artifacts_sha256'][nf.name]
neg=valid(cq.importers.importStep(str(nf)).val(),'native generic cutter')
def marker(q,x,y):return native_common(q,cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,13.2))).Volume()
e=math.pi*.025**2*.5
valid(U,'exact bay STEP reload');assert abs(U.Volume()-prior['bay']['native_volume_mm3'])<1e-5 and abs(neg.Volume()-9998.614783565328)<1e-5
assert max(prior['bay']['all_nine_source_cutter_residual_mm3'])<1e-5
rawfile=O/'bay-reloaded-PRINT-RAW-REVIEW.stl';U.translate((0,0,-11)).exportStl(str(rawfile),.025,.1,relative=False);raw1=audit(rawfile);assert raw1['topology_pass']
r['preflight']={'source_hashes':hashes,'reviewed_hidden_source_sha256':sha(a.source/'hidden_station-reviewed.py'),'prior_direct_raw':raw0,'reload_raw':raw1,'raw_reload_sha256':sha(rawfile),'bay_reload_volume_delta_mm3':abs(U.Volume()-prior['bay']['native_volume_mm3']),'source_cutter_nominal_delta_mm3':abs(neg.Volume()-9998.614783565328),'prior_hash_bound_all_nine_residual_mm3':prior['bay']['all_nine_source_cutter_residual_mm3'],'markers_expected_mm3':e,'actual_current_markers_mm3':[]}
for x,y in keys:
    v=marker(U,x,y);r['preflight']['actual_current_markers_mm3'].append(v);save();assert abs(v-e)<1e-10
print('EXACT WORLD BAY RELOAD PASS',r['preflight'],flush=True)
for xy in XYS:
    x,y=xy;g=pos(new_upper,xy);p=pos(into_upper,xy);d=pos(driver,xy)
    q={'xy':xy,'old_upper_stock_missing_mm3':vol(pos(old_upper,xy).cut(U)),
       'extended_upper_guard_missing_mm3':vol(g.cut(U)),
       'pilot_source_stock_missing_mm3':vol(p.cut(U)),
       'lower_existing_stock_witness_missing_mm3':vol(pos(old_lower,xy).cut(L)),
       'driver_lower_overlap_mm3':overlap(d,L),'M4x8_lower_overlap_mm3':overlap(pos(s8,xy),L),
       'conservative_head_lower_overlap_mm3':overlap(pos(head_guard,xy),L),
       'measured_insert_lower_overlap_mm3':overlap(pos(M,xy),L),
       'source_marker_overlap_mm3':[overlap(g,m)for m in marks],
       'source_wire_exit_overlap_mm3':[overlap(g,w)for w in wires],
       'service_pilot_overlap_mm3':[overlap(g,s)for s in services],
       'fixture_overlap_mm3':{k:overlap(g,v)+overlap(p,v)for k,v in fixtures.items()}}
    values=[q[k]for k in ['old_upper_stock_missing_mm3','extended_upper_guard_missing_mm3','pilot_source_stock_missing_mm3','lower_existing_stock_witness_missing_mm3','driver_lower_overlap_mm3','M4x8_lower_overlap_mm3','conservative_head_lower_overlap_mm3','measured_insert_lower_overlap_mm3']]+q['source_marker_overlap_mm3']+q['source_wire_exit_overlap_mm3']+q['service_pilot_overlap_mm3']+list(q['fixture_overlap_mm3'].values())
    q['pass']=max(values)<1e-6
    if not q['pass']:
        missing=g.cut(U);q['extended_missing_components']=[dict(mm3=vol(s),bounds=bbox(s))for s in missing.Solids() if s.Volume()>1e-8]
    r['stations'].append(q);save();print('station',xy,q,flush=True)
r['all_four_local_pass']=all(q['pass']for q in r['stations']);save()
if not r['all_four_local_pass']:raise SystemExit('One or more actual local guards blocked; no coupon export.')
# Both original guard loops passed actual current world-bay. Apply exact source
# hidden pilot profile at four existing positions, serial source Boolean, no clean.
r['hidden_cut']={'stage':'four native pilot cuts pending','stations':[],'all_nine_markers_mm3':[],'all_nine_cutter_residual_mm3':[],'service_changes':False}
pristine=U
for xy in XYS:
    tool=pos(pilot,xy);target=pos(into_upper,xy)
    before=U.Volume();pre=native_common(U,target).Volume()
    U=valid(native_cut(U,tool),'actual source hidden six pilot')
    after=U.Volume();remaining=native_common(U,target).Volume()
    delta=abs((before-after)-pre)
    q={'xy':xy,'pre_volume_mm3':pre,'removed_mm3':before-after,'volume_balance_delta_mm3':delta,'residual_mm3':remaining}
    r['hidden_cut']['stations'].append(q);save();print('ACTUAL PILOT CUT',q,flush=True)
    assert pre>0 and remaining<1e-6 and delta<1e-5
f=O/'upper-world-bay-hidden6.step';cq.exporters.export(U,str(f));r['hidden_cut']['step_sha256']=sha(f);r['hidden_cut']['native_volume_mm3']=U.Volume();r['hidden_cut']['stage']='all four native cuts exported, final gates pending';save()
f=O/'upper-world-bay-hidden6-PRINT-RAW-REVIEW.stl';U.translate((0,0,-11)).exportStl(str(f),.025,.1,relative=False)
r['raw']=audit(f);r['raw']['sha256']=sha(f);save();print('DIRECT RAW',r['raw'],flush=True);assert r['raw']['topology_pass']
roof_witness=new_upper.cut(pilot).clean();insert_witness=cyl(6.01/2+SHELL,START,START+LENGTH).cut(M).clean();lead=cyl(5.16/2,START+4.44,START+6)
for xy,q in zip(XYS,r['hidden_cut']['stations']):
    q['final']={'M4x8_upper_overlap_mm3':overlap(pos(s8,xy),U),'probable_lead_upper_overlap_mm3':overlap(pos(lead,xy),U),'roof_guard_material_missing_mm3':vol(pos(roof_witness,xy).cut(U)),'insert_wall_material_missing_mm3':vol(pos(insert_witness,xy).cut(U)),'measured_insert_upper_melt_interference_mm3_expected':overlap(pos(M,xy),U)}
    assert max(v for k,v in q['final'].items() if k!='measured_insert_upper_melt_interference_mm3_expected')<1e-6
    save();print('FINAL STATION',xy,q['final'],flush=True)
for x,y in keys:
    v=marker(U,x,y);r['hidden_cut']['all_nine_markers_mm3'].append(v);save();assert abs(v-e)<1e-10
for x,y in keys:
    v=native_common(U,neg.translate((x,y,11))).Volume();r['hidden_cut']['all_nine_cutter_residual_mm3'].append(v);save();print('cavity residual',x,y,v,flush=True);assert v<1e-5
r['hidden_cut']['stage']='world bay plus four native hidden measured6 pilot geometry PASS; no service, full assembly or print release'
save();print('HIDDEN SIX PILOT GATES PASS',flush=True)
