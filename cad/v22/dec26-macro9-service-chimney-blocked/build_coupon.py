"""Macro9 M4 service station diagnostic, isolated parametric native solids.
Uses actual source plate/pilot tools. Never edits full body. Tested at rear
hatch (9,33.5) against exact current nine-cavity key slab and exact lower.
"""
from dataclasses import replace
from pathlib import Path
import argparse,hashlib,math,json,sys
import cadquery as cq
V=cq.Vector
A=argparse.ArgumentParser()
A.add_argument('--source',type=Path,required=True);A.add_argument('--lower',type=Path,required=True)
A.add_argument('--upper',type=Path,required=True);A.add_argument('--hardware',type=Path,required=True)
A.add_argument('--out',type=Path,required=True);a=A.parse_args();O=a.out;O.mkdir(exist_ok=True)
sys.path.insert(0,str(a.source))
from door_m4 import Battery,Hardware,screw
from pilot_roof_native import roof_tip_tool
from plate_m4_recess import PlateRecess,plate_m4_recess
from raw_mesh_audit_vector import audit
h=Hardware();bp=Battery();p6=replace(h,insert_length=6.,insert_outer_radius=3.005,pilot_depth=6.5)
R=5.15;CR=.25;SEAM=11.;END6=p6.insert_start+p6.pilot_depth
APEX6=END6+p6.pilot_radius-p6.roof_tip_radius
TIP=.10; OUTER_TOP=END6+R-TIP
POCKET_R=R+CR;POCKET_TAPER_Z=END6+CR;POCKET_TOP=POCKET_TAPER_Z+POCKET_R-TIP
THICK=1.60;E45=2.30 # chosen >sqrt(2)*THICK (1.626 nominal plane-normal)
X,Y=9.,33.5
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def valid(q,n):assert q.isValid() and len(q.Solids())==1,(n,q.isValid(),len(q.Solids()));return q
def vol(q):return sum(s.Volume(1e-7)for s in q.Solids())
def ov(q,w):return vol(q.intersect(w))
def cyl(r,z0,z1):return cq.Solid.makeCylinder(r,z1-z0,V(0,0,z0))
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def octstock(z0,z1,w=30,d=30):
    x=w/2;y=d/2;c=2.
    return cq.Workplane('XY').polyline([(-x+c,-y),(x-c,-y),(x,-y+c),(x,y-c),(x-c,y),(-x+c,y),(-x,y-c),(-x,-y+c)]).close().extrude(z1-z0).val().translate((0,0,z0))
def cone_solid(r,start,shoulder,tip=.1):
    end=shoulder+r-tip
    return valid(cq.Workplane('XZ').polyline([(0,start),(r,start),(r,shoulder),(tip,end),(0,end)]).close().revolve(360,(0,0),(0,1)).val(),'45 deg profile')
def bore(hw):return roof_tip_tool(bp,hw).translate((0,-bp.screw_y,0))
def screw_nom(length):return screw(bp,replace(h,screw_length=length)).translate((0,-bp.screw_y,0))
def marking(q,z,ident):
    # Two separated visible engravings on flat nonfunctional sample land only.
    # Actual glyph height of nominal font 6mm is roughly4.4; check land/depth by exact native difference.
    tools=[]
    for t,y in [(ident,-10.5),('R01',10.5)]:
        wp=cq.Workplane('XY').workplane(offset=z-.4).text(t,5.5,.5,combine=False,font='DejaVu Sans Mono',kind='bold').translate((0,y,0)).val()
        tools.append(wp)
    before=vol(q);t=cq.Compound.makeCompound([s for w in tools for s in w.Solids()])
    assert ov(t,cyl(8.0,z-.5,z+.2))<1e-7,ident
    v=valid(q.cut(*tools).clean(),ident);assert before-vol(v)>0
    return v
def write(q,name,pose_z,report):
    step=O/(name+'.step');stl=O/(name+'.stl')
    cq.exporters.export(q,str(step));q.translate((0,0,-pose_z)).exportStl(str(stl),.025,.1,relative=False)
    r=audit(stl);assert r['topology_pass'],r
    report[name]=dict(raw=r,step_sha256=sha(step),stl_sha256=sha(stl),native_solid_valid=True)
    print('export',name,r['triangles'],flush=True)
# actual original tools and geometry dimensions
old=bore(h);new=bore(p6)
chimney=cone_solid(R,SEAM-.30,END6)
pocket=cone_solid(POCKET_R,SEAM-.10,POCKET_TAPER_Z)
# 1.6mm plane-normal roof/side guard via parallel cone offset
lower_shell_req=cone_solid(p6.pilot_radius+E45,SEAM,END6).cut(new).clean()
upper_guard=cone_solid(POCKET_R+E45,SEAM,POCKET_TAPER_Z)
upper_shell_req=upper_guard.cut(pocket).clean()
plate_tool=plate_m4_recess(PlateRecess(h.cover_bottom,h.seat_z,h.boss_top),(0,0))
plate=valid(octstock(-2,0).fuse(cyl(h.boss_radius,0,h.boss_top)).clean().cut(plate_tool).clean(),'original plate/boss')
lower4=valid(octstock(0,SEAM).cut(old).clean(),'historical lower 4mm')
upper4=valid(octstock(SEAM,21.1).cut(old).clean(),'historical upper roof continuation')
lower6=valid(octstock(0,SEAM).fuse(chimney).clean().cut(new).clean(),'lower-owned boss 6mm')
upper6=valid(octstock(SEAM,21.1).cut(pocket).clean(),'separable upper pocket')
insert=cyl(3.005,p6.insert_start,p6.insert_start+6)
lead=cyl(5.16/2,p6.insert_start+4.44,p6.insert_start+6)
insert_shell_req=cyl(3.005+THICK,6.5,p6.insert_start+6).cut(cyl(3.005,6.5,p6.insert_start+6)).clean()
r={'scope':'isolated coupon and rear station native local geometry guard only; no final case geometry or physical release','station_world_xy':[X,Y],'source_hashes':{},'dimensions':dict(seat_z=h.seat_z,external_plate_z=-2.,plate_thickness=2.,seam_z=SEAM,insert_start=p6.insert_start,insert_end=p6.insert_start+6,straight_end_4=h.insert_start+h.pilot_depth,straight_end_6=END6,pilot_apex_6=APEX6,chimney_radius=R,chimney_top=OUTER_TOP,pocket_radius=POCKET_R,pocket_top=POCKET_TOP,radial_clearance=CR,roof_normal_shell_nominal=E45/math.sqrt(2),upper_guard_top=POCKET_TAPER_Z+POCKET_R+E45-TIP,flat_head_seat_unchanged=True),'checks':{}}
c=r['checks']
c.update(lower_upper_4=ov(lower4,upper4),lower_upper_6=ov(lower6,upper6),plate_lower_4=ov(plate,lower4),plate_lower_6=ov(plate,lower6),insert_upper_6=ov(insert,upper6),lead_lower_6=ov(lead,lower6),insert_shell_missing_6=vol(insert_shell_req.cut(lower6)),lower_roof_guard_missing=vol(lower_shell_req.cut(lower6)),upper_roof_guard_missing=vol(upper_shell_req.cut(upper6)))
c['m4x8']=dict(lower4=ov(screw_nom(8),lower4),upper4=ov(screw_nom(8),upper4),lower6=ov(screw_nom(8),lower6),upper6=ov(screw_nom(8),upper6),plate=ov(screw_nom(8),plate))
c['nominal_insert_melt_interference_mm3_expected']=ov(insert,lower6)
# Shaft-only hypothetical wrong lengths, not approved hardware.
c['wrong_screw_hypothetical']={str(l):dict(lower6=ov(screw_nom(l),lower6),upper6=ov(screw_nom(l),upper6)) for l in [10,12]}
c['upward_upper_mate_motion']=[dict(dz=z,lower_overlap=ov(lower6,upper6.translate((0,0,z))),insert_overlap=ov(insert,upper6.translate((0,0,z))))for z in [0,.25,.5,1,2,4,6,8,12]]
assert max(c[k]for k in ['lower_upper_4','lower_upper_6','plate_lower_4','plate_lower_6','insert_upper_6','lead_lower_6','insert_shell_missing_6','lower_roof_guard_missing','upper_roof_guard_missing'])<1e-6,c
assert max(c['m4x8'].values())<1e-6
assert max(max(x['lower_overlap'],x['insert_overlap'])for x in c['upward_upper_mate_motion'])<1e-6
assert c['wrong_screw_hypothetical']['12']['lower6']>0
# Original lower geometry before Z10.95 must remain identical to source hypothetical baseline,
# including plate/boss and flat bearing seat. Only candidate chimney and longer straight pilot near seam.
lowclip=box(-20,20,-20,20,0,10.95)
c['sub_10p95_material_difference_mm3']=max(vol(lower6.intersect(lowclip).cut(lower4)),vol(lower4.intersect(lowclip).cut(lower6)))
assert c['sub_10p95_material_difference_mm3']<1e-6
r['generic_stage']='passed';(O/'audit.json').write_text(json.dumps(r,indent=2));print('generic coupon nominal native geometry passed',flush=True)
# exact current native actual-case guard (do not cut full model; subtract actual stock from small guard)
L=a.lower/'lower-capture.step';U=a.upper/'upper-row3-local.step';D=a.lower/'battery-door.step'
for f,expected in [(L,'5f6c47bc03b71c5c886ae387b97e7959b13ce67241d2d71bd2950165a15c46bb'),(U,'924839abf056e446236886acac15f00c20e86fd527732b1796d3866daea073ea'),(D,'73f650a0494ce0f1262799b7fbc04b206f4584d5fd7c6d3f8d80c93707e12621')]:
    assert sha(f)==expected; r['source_hashes'][f.name]=expected
measured=a.hardware/'measured-maximum-envelope.step';m=cq.importers.importStep(str(measured)).val();bb=m.BoundingBox();assert abs(bb.xlen-6.01)<1e-6 and abs(bb.zlen-6)<1e-6;r['source_hashes'][measured.name]=sha(measured)
# verification actual lower anchor through tiny overlap zone, source bore and retained material;
# existing old pilot taper begins10.95, so subtract old void, not falsely require metal in the bore.
lower_actual=cq.importers.importStep(str(L)).val()
anchor=chimney.intersect(box(-9,9,-9,9,10.7,SEAM)).cut(old).clean()
def pos(q):return q.translate((X,Y,0))
ga=r['actual_local_guard']={}
ga['lower_anchor_missing_mm3']=vol(pos(anchor).cut(lower_actual));print('actual lower anchor',ga['lower_anchor_missing_mm3'],flush=True)
# Upper current actual key slab local -> world Z11. Check complete surrounding guard, not just cavity noncollision.
# No controller bay/final closure/pilots/shoulders have been applied yet.
upper_actual=cq.importers.importStep(str(U)).val().translate((0,0,SEAM))
ga['upper_required_full_stock_missing_mm3']=vol(pos(upper_guard).cut(upper_actual));print('actual upper gland stock missing',ga['upper_required_full_stock_missing_mm3'],flush=True)
# Native measured-envelope placement and physical surrounding stationary geometry checks.
positioned_m=pos(m.translate((0,0,p6.insert_start)))
ga['measured_insert_interference_with_old_upper_before_new_pocket_mm3']=ov(positioned_m,upper_actual)
for name in ['pack-clearance','terminal-guard','reference-sled-frame','power-holder','power-grip']:
    f=a.lower/(name+'.step');q=cq.importers.importStep(str(f)).val()
    ga[name+'_chimney_overlap_mm3']=ov(pos(chimney),q)
    ga[name+'_pocket_overlap_mm3']=ov(pos(pocket),q)
ga['lower_anchor_required_mm3']=vol(anchor)
r['actual_local_pass']=ga['lower_anchor_missing_mm3']<1e-6 and ga['upper_required_full_stock_missing_mm3']<1e-6 and all(x<1e-6 for k,x in ga.items()if k.endswith('_overlap_mm3'))
r['scope_limit']='actual local current native key slab and lower at rear hatch station only; final upper features, adjacent stations, guide/cover paths, physical heat, material/force, slicer and final module replay not qualified'
(O/'audit.json').write_text(json.dumps(r,indent=2));print('actual local scope pass',r['actual_local_pass'],ga,flush=True)
if not r['actual_local_pass']:raise SystemExit('actual guard failed, no coupon print artifacts approved')
# Labels only on isolated stocks, outside protected radius. Two independent 4/6 styles.
r['coupon_exports']={}
for name,q,z,text,labelz in [('TMK-S4L-R01',lower4,0,'TMK-S4L',SEAM),('TMK-S4U-R01',upper4,SEAM,'TMK-S4U',21.1),('TMK-S4P-R01',plate,-2,'TMK-S4P',0),('TMK-S6L-R01',lower6,0,'TMK-S6L',SEAM),('TMK-S6U-R01',upper6,SEAM,'TMK-S6U',21.1),('TMK-S6P-R01',plate,-2,'TMK-S6P',0)]:
    q=marking(q,labelz,text);write(q,name,z,r['coupon_exports'])
    (O/'audit.json').write_text(json.dumps(r,indent=2))
r['coupon_digital_gate']='native isolated geometry and exact local stock guards; physical/slicer untested; diagnostic only'
(O/'audit.json').write_text(json.dumps(r,indent=2));print('DONE',flush=True)
