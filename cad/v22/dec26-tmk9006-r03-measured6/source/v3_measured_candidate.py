"""One isolated V3 measured 6.0mm nominal baseline side source candidate.
No original coupon overwritten, no tighter shaft variant, no full case.
Save native engineering proof before any optional shared-helper label.
"""
import argparse,sys,json,math,hashlib
from pathlib import Path
from dataclasses import replace
import cadquery as cq
from cadquery import Vector as V
from measured_insert import MeasuredInsert,conservative_envelope,probable_lead_envelope,placed
P0=argparse.ArgumentParser();P0.add_argument('--repo',type=Path,required=True);P0.add_argument('--helper',type=Path,required=True);P0.add_argument('--out',type=Path,required=True);A=P0.parse_args()
root=A.repo.resolve()/'cad/v22';src=root/'dec26-determinate-alignment-coupon'
sys.path[:0]=[str(src),str(A.helper.resolve()),str(root/'dec26-common-m4-station-dfm')]
from determinate import P,parts,hardware,cyl,box
from datum_audit import audit as datum_audit
from raw_audit import raw
def vol(q):return sum(s.Volume(1e-8)for s in q.Solids())
def ov(a,b):return vol(a.intersect(b))
def valid(q):assert q.isValid() and len(q.Solids())==1;return q
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def bounds(q):b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def marks(p,a,b):
 # Immutable V3 verify_v3.py witness cuts copied, no original exports mutated.
 a=a.cut(box(-2.45,-2.05,-8.9,-7.8,p.h-.32,p.h+.1),box(-2.2,-1.8,-9.1,-8.72,18,20),box(-2.45,-2.05,7.8,8.9,-.1,.27)).clean()
 b=b.cut(box(2.05,2.45,-8.9,-7.8,p.h-.32,p.h+.1),box(1.8,2.2,-9.1,-8.72,18,20),box(2.05,2.45,7.8,8.9,-.1,.27)).clean()
 return valid(a),valid(b)
pM=MeasuredInsert();p0=P();p=replace(p0,insert_len=pM.length,insert_od=pM.max_od,tip_extra=1.4)
assert p.clearance==p0.clearance==.25 and p.shaft_r==p0.shaft_r==2.85 and p.pilot_r==p0.pilot_r==2.8 and p.grip==p0.grip==4
a0,b0=parts(p);h,sh,pi,g,bg,s,drv,heat=hardware(p)
h0,sh0,pi0,g0,bg0,s0,drv0,heat0=hardware(p0)
# Exact native entrance (including side access) unchanged up to former straight
# pilot's trailing plane t=9.4, stop slightly before plane.
entry_witness=cyl(p,-13.9,9.39,9.)
en0=pi0.intersect(entry_witness).clean();en1=pi.intersect(entry_witness).clean()
entry=[vol(en0.cut(en1)),vol(en1.cut(en0))];assert max(entry)<1e-7,entry
assert max(vol(h.cut(h0)),vol(h0.cut(h)),vol(sh.cut(sh0)),vol(sh0.cut(sh)))<1e-7
a,b=marks(p,valid(a0.cut(h,sh).clean()),valid(b0.cut(pi).clean()))
d=A.out.resolve();d.mkdir(parents=True,exist_ok=True)
# Exact full length measured conservative insert envelope guard.
full=placed(conservative_envelope(pM),p.s+p.n*p.grip,p.n)
collar=placed(probable_lead_envelope(pM),p.s+p.n*p.grip,p.n)
ring=cyl(p,p.grip,p.grip+p.insert_len,pM.max_od/2+.8).cut(full).clean()
full_wall=vol(ring.cut(b));assert full_wall<1e-7
nominal=[ov(a,b),ov(s,a),ov(s,b),ov(drv,a),ov(heat,b),vol(g.cut(b0)),vol(bg.cut(a0)),ov(collar,b)]
assert max(nominal)<1e-7,nominal
datum=datum_audit(p,a,b,(0,0,0));assert datum['counts']=={'X':2,'Y':1,'Z':3} and datum['rank']==6 and datum['all_compressive']
# Actual source p.hardware + original offset formulas. Full measured 6mm
# guard around shifted insert, actual conservative source Ø7.22 head.
offset=[]
for dx,limit in [(0.,.35),(.30,.35),(.50,.25)]:
 pos=V(dx,0,0);q=b.translate(pos);axial=pos.dot(p.n);baseoff=pos-p.n*axial
 for du,dv in [(-limit,-limit),(-limit,limit),(limit,-limit),(limit,limit),(0,0)]:
  shift=p.u*du+p.v*dv;off=baseoff+shift;_,_,_,_,_,scr,driver,_=hardware(p,off)
  gg=cyl(p,p.grip,p.grip+p.insert_len,pM.max_od/2+.8,shift)
  vals=[ov(scr,a),ov(scr,q),ov(driver,a),ov(a,q),vol(gg.cut(b0))]
  r=dict(dx=dx,du=du,dv=dv,actual_projection_mm=8-p.grip-axial,guard_mm3=vals,pass_case=max(vals)<1e-7);offset.append(r)
assert all(x['pass_case']for x in offset),offset
# Actual native closed/expanded straight-pilot roof shell ranks around longer
# blind pocket, no body shape or datum alteration.
tip=p.grip+p.insert_len+p.tip_extra;end=p.s+p.n*tip
shell=[]
for w in (.8,1.2,1.6):
 c=cyl(p,p.grip+p.insert_len,tip,p.pilot_r+w)
 up=cq.Solid.makeLoft([cq.Wire.makeCircle(p.pilot_r+w,end,p.n),cq.Wire.makeCircle(.05+w,end+V(0,0,4.35+w),V(0,0,1))],ruled=True)
 z=c.fuse(up).clean().cut(pi).clean()
 shell.append(dict(wall_mm=w,missing_mm3=vol(z.cut(b))))
assert shell[0]['missing_mm3']<1e-7,shell
# Persist engineering proof before any optional label; raw direct no repair.
step=d/'engineering-measured6-side.step';stl=d/'engineering-measured6-side.stl'
cq.exporters.export(b,str(step));b.exportStl(str(stl),.015,.08,relative=False);raw_result=raw(stl);assert raw_result['pass'],raw_result
report=dict(scope='isolated native measured 6mm V3 side engineering candidate. Same datum/contact and original center. Intended M4x8, no physical fit/torque or production claim; original old exports untouched.',part_number='TMK-9006',revision='R03',fit='NOM .25 S shared matched center receptor profile',insert_len_mm=p.insert_len,observed_od_mm=p.insert_od,pilot_d_mm=p.pilot_r*2,shaft_d_mm=p.shaft_r*2,grip_mm=p.grip,straight_from_insert_face_mm=p.insert_len+p.tip_extra,rear_relief_mm=p.tip_extra,original_entry_native_directional_mm3=entry,nominal_guards_mm3=nominal,full_length_08_ring_guard_missing_mm3=full_wall,actual_datum=datum,offset=offset,roof_shell=shell,nominal_source_assembled_XYZ_mm=[34.5,18.,23.],actual_native_bounds=bounds(b),direct_raw=raw_result,engineering_file_sha256={step.name:sha(step),stl.name:sha(stl)})
(d/'engineering-audit.json').write_text(json.dumps(report,indent=2));print('ENGINEERING PASS',nominal,shell,raw_result,flush=True)
# Actual source pose, optional badge ONLY outside original domain and all
# original functional material. Native shared helper and actual tracked font.
# If any label gate fails, preserve engineering proof only, no print file.
from part_label import LabelSpec,Guard,IDENTITY,validate_spec,lines_for,line_shapes,prism,projected_screen,apply_label
FONT=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
s0=LabelSpec(part_number='TMK-9006',revision='R03',origin=(0,0,2.65),normal=(0,0,1),x_dir=(1,0,0),print_transform=IDENTITY,font_family='DejaVu Sans',mode='engraved',size_mm=6.4,depth_mm=.5,stroke_mm=.8,label_format='stacked',revision_offset_y_mm=-7.4,tracking_mm=.8,edge_land_mm=2.,fit_profile='standard',clearance_value=.25,clearance_unit='mm',fit_dimension='CLR',print_calibration=True,calibration_with_revision=True,side_mark='S',fit_display='nominal_offset',nominal_reference=.25,signed_delta=0.,side_mark_with_revision=True,surface_description='integral outboard side coupon badge; original +Z print pose, matched receiver nominal .25, not actual insert pilot')
text,_=validate_spec(s0);ls=lines_for(s0,text);outlines=line_shapes(FONT,s0,ls);lb=outlines.BoundingBox();screen=projected_screen(prism(outlines,.55,-.5),[.4,.8]);print('FONT PASS',ls,lb.xlen,lb.ylen,flush=True)
B=b.BoundingBox();z=B.zmin+2.65;width=math.ceil(lb.xlen+4.5);height=math.ceil(lb.ylen+4.5);cx=B.xmax+width/2;cy=(B.ymin+B.ymax)/2;oy=cy-(lb.ymin+lb.ymax)/2
spec=replace(s0,origin=(cx,oy,z));domain=box(B.xmin,B.xmax,B.ymin,B.ymax,B.zmin,B.zmax)
pad=box(B.xmax-.8,B.xmax+width,cy-height/2,cy+height/2,B.zmin,z)
badge=valid(b.fuse(pad).clean());added=badge.cut(b).clean()
assert vol(b.cut(badge))<1e-7 and ov(added,domain)<1e-7
gs={'source_mate':a,'screw_access':h,'shaft':sh,'insert_pilot_roof':pi,'insert_full_guard':g,'head_bearing':bg,'screw':s,'driver':drv,'heater':heat}
pre={n:ov(added,g)for n,g in gs.items()};assert max(pre.values())<1e-7,pre
faces=[f for f in badge.Faces() if f.geomType()=='PLANE' and abs(f.Center().z-z)<1e-6 and f.normalAt().z>.99 and f.Center().x>B.xmax+1];assert len(faces)==1
safe=box(B.xmax+1.,B.xmax+width-1.,cy-height/2+1.,cy+height/2-1.,z-.501,z+.101)
fast=cq.Compound.makeCompound([g for n,g in gs.items()if n!='source_mate'])
guards={'marker':Guard(not_applicable_reason='generic printed calibration has no source marker'),'seat':Guard(solid=domain),'mate':Guard(solid=a),'fastener':Guard(solid=fast),'wire':Guard(not_applicable_reason='no wire'),'route':Guard(not_applicable_reason='no wire route; extraction moves tagged side outward +X')}
q,r=apply_label(badge,spec,faces[0],safe,guards,FONT)
protected=q.intersect(domain).clean();diff=[vol(b.cut(protected)),vol(protected.cut(b))];assert max(diff)<1e-7
added=q.cut(b).clean();post={n:ov(added,g)for n,g in gs.items()};assert max(post.values())<1e-7
r['engineering_baseline_sha256']=report['engineering_file_sha256'];r['geometry']=dict(badge_width_mm=width,badge_height_mm=height,badge_thickness_mm=2.65,remaining_land_mm=2.15,original_side_domain_directional_mm3=diff,added_label_guard_overlap_mm3=post,fit_basis='matched center .25 profile, not measured insert pilot Ø5.6',source_helper_sha256=sha(A.helper/'part_label.py'),catalog_release=False)
ps=d/'TMK-9006-R03-measured6-candidate.step';pm=d/'TMK-9006-R03-measured6-candidate.stl'
cq.exporters.export(q,str(ps));q.exportStl(str(pm),.015,.08,relative=False);r['direct_raw']=raw(pm);assert r['direct_raw']['pass']
r['files_sha256']={ps.name:sha(ps),pm.name:sha(pm)}
(d/'label-audit.json').write_text(json.dumps(r,indent=2));print('MARKED PRINT CANDIDATE PASS',r['printed_lines'],r['geometry'],r['direct_raw'],flush=True)
