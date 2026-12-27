"""Bounded structural four-station measured6 feasibility and isolated coupon.
Actual current nine-key local upper and lower retained unchanged. No service changes.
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
lf=a.lower/'lower-capture.step';uf=a.upper/'upper-row3-local.step';mf=a.hardware/'measured-maximum-envelope.step'
L=source(lf,'5f6c47bc03b71c5c886ae387b97e7959b13ce67241d2d71bd2950165a15c46bb')
U=source(uf,'924839abf056e446236886acac15f00c20e86fd527732b1796d3866daea073ea').translate((0,0,SEAM))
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
r={'scope':'four isolated hidden pilot/stock feasibility checks against exact actual 9-key slab before final upper bay/capture and future 4mm service roofs; not final assembly or physical','source_hashes':{f.name:sha(f)for f in [lf,uf,mf]},'source_witness_sha256':sha(a.wire_source/'wire_exit.py'),'dimensions':dict(M4x8=True,seat_z=SEAT,head_bottom_z=SEAT-4,screw_tip_z=SEAT+8,insert_start=START,insert_end=START+LENGTH,straight_end=STRAIGHT,apex_z=APEX,guard_apex_z=STRAIGHT+PILOT_R+E45-TIP,radial_guard_mm=E45,normal_roof_guard_mm=E45/math.sqrt(2),nominal_engagement_mm=4,measured_OD=6.01,lead_diameter_probable=5.16),'stations':[]}
def save(): (O/'audit.json').write_text(json.dumps(r,indent=2))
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
# Isolated coupon of same axial stack. Representative (38,34), nearest well edge;
# no claim sample recreates the full local curved shell. Extension lower nonfunctional marking land.
lower=valid(stock(32,40,0,SEAM).cut(head_tool).clean(),'lower isolated sample')
upper=valid(stock(28,26,SEAM,29).cut(pilot).clean(),'upper isolated sample')
baseline=valid(stock(28,26,SEAM,29).cut(pilot4).clean(),'historical upper comparison only')
roof_witness=new_upper.cut(pilot).clean()
insert_witness=cyl(6.01/2+SHELL,START,START+LENGTH).cut(M).clean()
lead=cyl(5.16/2,START+4.44,START+6)
c=r['coupon_native_checks']={
 'lower_upper_overlap_mm3':overlap(lower,upper),
 'M4x8_lower_overlap_mm3':overlap(s8,lower),
 'M4x8_upper_overlap_mm3':overlap(s8,upper),
 'head_guard_overlap_mm3':overlap(head_guard,lower),
 'driver_lower_overlap_mm3':overlap(driver,lower),
 'measured_insert_lower_overlap_mm3':overlap(M,lower),
 'probable_lead_upper_overlap_mm3':overlap(lead,upper),
 'roof_guard_material_missing_mm3':vol(roof_witness.cut(upper)),
 'insert_wall_material_missing_mm3':vol(insert_witness.cut(upper)),
 'measured_insert_upper_melt_interference_mm3_expected':overlap(M,upper),
 'old4_measured6_interference_mm3':overlap(M,baseline),
 'hypothetical_wrong_screws_upper_overlap_mm3':{str(n):overlap(screw_at(n),upper)for n in [10,12]},
 'upper_lift_sample_mm3':[overlap(lower,upper.translate((0,0,z)))for z in [0,.25,.5,1,2,4,8,12]]}
assert max(v for k,v in c.items()if type(v) in (int,float) and k not in ['measured_insert_upper_melt_interference_mm3_expected','old4_measured6_interference_mm3'])<1e-6,c
assert c['hypothetical_wrong_screws_upper_overlap_mm3']['12']>0
assert max(c['upper_lift_sample_mm3'])<1e-6
# Mark on upward nonfunctional extension (lower coupon not in upper mating footprint) and upper top.
def label(q,z,ident,ys):
    ts=[]
    for text,y in [(ident,ys[0]),('R01',ys[1])]:
        t=cq.Workplane('XY').workplane(offset=z-.4).text(text,5.5,.5,combine=False,font='DejaVu Sans Mono',kind='bold').translate((0,y,0)).val()
        ts.append(t)
    if z==SEAM:assert max(overlap(t,stock(28,26,SEAM-.5,SEAM+.2))for t in ts)<1e-6
    assert max(overlap(t,cyl(6.,z-.5,z+.2))for t in ts)<1e-6
    q2=valid(q.cut(*ts).clean(),ident);assert vol(q)-vol(q2)>0
    return q2
r['coupon_exports']={}
for name,q,print_z,markz,ys,txt in [('TMK-H6L-R01',lower,0,SEAM,(-16.5,16.5),'TMK-H6L'),('TMK-H6U-R01',upper,SEAM,29,(-9.,9.),'TMK-H6U')]:
    q=label(q,markz,txt,ys)
    f=O/(name+'.step');m=O/(name+'.stl');cq.exporters.export(q,str(f));q.translate((0,0,-print_z)).exportStl(str(m),.025,.1,relative=False)
    raw=audit(m);assert raw['topology_pass'],raw
    r['coupon_exports'][name]={'raw':raw,'step_sha256':sha(f),'stl_sha256':sha(m),'world_z':print_z,'native_valid':True}
    save();print('coupon exported',name,raw['triangles'],flush=True)
r['coupon_stage']='isolated measured6 structural diagnostic only, not physically tested, not final case approval'
r['remaining']='Final upper native features and all whole-case interfaces, actual heat-set technique, supplier quality, print/slicer/physical torque, measured harness and heat tool diameter remain unverified. Five service stations unchanged 4mm.'
save();print('DONE',flush=True)
