"""Separate actual candidate 2mm cover + battery hatch for compact wireless
native M4 modules. Hidden body joining heads remain beneath panel. All plate
hardware same M4×8, native .4 chamfer/Ø7.5 counterbore. No source donor."""
from pathlib import Path
import sys,json,math,cadquery as cq
sys.path[:0]=['.'];from narrow_merged import *
from plate_m4_recess import PlateRecess,plate_m4_recess
from raw_mesh_audit_vector import audit
from door_m4 import screw
D=Path('../macro9/compact-native/wireless-modular');M=D/'M4-joining';O=D/'service-plate';O.mkdir(exist_ok=True);V=cq.Vector;ld=lambda p:cq.importers.importStep(str(p)).val()
top=ld(M/'upper-key-module-M4.step');base=ld(M/'lower-electronics-base-M4.step');joins=ld(M/'four-common-SHCS.step');pack=ld(D/'measured-pack-clearance.step');terminal=ld(D/'measured-terminal-guard.step');shield=ld(D/'nonconductive-barrier-envelope.step')
# Door actual native union outline: 36×50 center, two narrow tabs with
# M4 screw bosses; generous access perimeter without a fragile 4mm frame.
def hatch(z,h,allowance=0):
 a=rounded(36+2*allowance,50+2*allowance,3+allowance,z,h,9,0)
 b=rounded(16.5+2*allowance,19+2*allowance,2+allowance,z,h,9,29.6)
 c=rounded(16.5+2*allowance,17+2*allowance,2+allowance,z,h,9,-29.0)
 return valid(fuse(a,b,c).clean(),'native battery service hatch outline')
cover=rounded(92,84,5,-2,2,0,0);door=hatch(-2,2,0);ap=hatch(-2.1,2.2,.2);cover=valid(cut(cover,ap),'native separate battery hatch aperture')
p=Battery();h=Hardware();door_mounts=[(9,-31.5),(9,33.5)]
# Three cover fasteners, separate from concealed deep joining screws;
# door two independently removed; each chosen with actual native tool test.
cover_candidates=[(-34,14),(40,-10),(40,10),(-34,5),(-26,26),(39,-16),(39,16),(38,0)]
r={'scope':'actual native candidate separate compact battery door and broad service plate; purchased physical fit and release/driver/current tests pending','port_access':'compact body provisional side bay front; final USB panel/plug access separate','plate_bottom_z':-2.,'door_bottom_z':-2.,'body_screw_heads_world_z':[3.,7.],'candidates':[]}
def test(x,y):
 t=new_rear_tool(p,h).translate((x,y-p.screw_y,0));bottom=cq.Solid.makeBox(100,100,11,V(-50,-50,0));upper=cq.Solid.makeBox(100,100,10,V(-50,-50,11));lo=intersect(t,bottom);hi=intersect(t,upper)
 bg=cq.Solid.makeCylinder(6,11,V(x,y,0));lost=cut(bg,base).Volume();missing_hi=hi.Volume()-overlap(hi,top)
 r={ 'xy':[x,y],'lower_structural_guard_missing_mm3':lost,'upper_tool_material_missing_mm3':missing_hi,'existing_hidden_join_overlap':overlap(t,joins),'hardware_guard':{k:overlap(t,q)for k,q in [('pack',pack),('terminal',terminal),('shield',shield)]} }
 return t,r
selected=[]
for xy in door_mounts:
 t,a=test(*xy);r['candidates'].append({'role':'door',**a});print('door candidate',a,flush=True);assert max(a['lower_structural_guard_missing_mm3'],abs(a['upper_tool_material_missing_mm3']),a['existing_hidden_join_overlap'],*a['hardware_guard'].values())<1e-6;selected.append(('door',xy,t))
for xy in cover_candidates:
 if len([q for q in selected if q[0]=='cover'])>=3:break
 if any(math.hypot(xy[0]-p0[0],xy[1]-p0[1])<12 for _,p0,_ in selected):continue
 t,a=test(*xy);g=cq.Solid.makeCylinder(h.boss_radius,h.boss_top,V(*xy,0));panel_g=cq.Solid.makeCylinder(h.boss_radius,2,V(*xy,-2))
 a['cover_panel_radial_guard_missing_mm3']=cut(panel_g,cover).Volume();print('cover candidate',a,flush=True);r['candidates'].append({'role':'cover',**a})
 if max(a['lower_structural_guard_missing_mm3'],abs(a['upper_tool_material_missing_mm3']),a['existing_hidden_join_overlap'],a['cover_panel_radial_guard_missing_mm3'],*a['hardware_guard'].values())<1e-6:selected.append(('cover',xy,t))
r['selected']=[(n,xy)for n,xy,t in selected];assert len(selected)==5
# Actual source native material and plate modification. Original join case
# remains immutable. Pilot extends past base interface in native upper solid.
ss=[]
for role,(x,y),t in selected:
 base=valid(cut(base,t),'native common plate M4 lower pilot');top=valid(cut(top,t),'native plate pilot upper conical finish')
 q=door if role=='door' else cover;q=valid(fuse(q,cylinder(h.boss_radius,h.boss_top,x,y,0)).clean(),'native plate M4 boss');q=valid(cut(q,plate_m4_recess(PlateRecess(h.cover_bottom,h.seat_z,h.boss_top),(x,y))),'native common plate cylindrical head bore')
 if role=='door':door=q
 else:cover=q
 ss.append(screw(p,h).translate((x,y-p.screw_y,0)))
r['mating_pairs']={k:overlap(a,b)for k,a,b in [('top/base',top,base),('cover/base',cover,base),('cover/top',cover,top),('door/base',door,base),('door/top',door,top),('cover/door',cover,door),('cover/hidden-joins',cover,joins),('door/hidden-joins',door,joins),('pack/door',pack,door),('terminal/door',terminal,door),('pack/cover',pack,cover),('terminal/cover',terminal,cover),('pack/base',pack,base),('shield/base',shield,base),('shield/top',shield,top)]};assert max(r['mating_pairs'].values())<1e-5
r['screws']=[{k:overlap(q,v)for k,v in [('base',base),('top',top),('cover',cover),('door',door),('hidden_join',joins)]}for q in ss];assert max(a for t in r['screws']for a in t.values())<1e-5
# Actual pure downward service translation, per-screw removed; collision
# with pack is not expected; test continuous extrusion of door side profile
# using sampled positions conservatively (not full continuous proof).
r['door_downward_sample']=[]
for z in (0,-.25,-.5,-1,-2,-4,-8,-15):
 q=door.translate((0,0,z));r['door_downward_sample'].append({'z_shift':z,'base':overlap(q,base),'cover':overlap(q,cover),'pack':overlap(q,pack),'hidden_join':overlap(q,joins)})
assert max(v for a in r['door_downward_sample']for k,v in a.items()if k!='z_shift')<1e-5
r['raw']={}
for stem,q in [('upper-key-module-M4-service',top),('lower-electronics-base-M4-service',base),('bottom-cover',cover),('battery-door',door),('five-service-SHCS',cq.Compound.makeCompound(ss))]:
 cq.exporters.export(q,str(O/(stem+'.step')));f=O/(stem+'-RAW-REVIEW.stl');q.translate((0,0,-q.BoundingBox().zmin)).exportStl(str(f),.025,.1);r['raw'][stem]=audit(f);print(stem,r['raw'][stem],flush=True)
(O/'actual-modular-service-plate-audit.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
