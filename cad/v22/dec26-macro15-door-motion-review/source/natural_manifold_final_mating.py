"""Actual simplified manifold body with owner-profile new plates and common screws.
Registration and sampled actual battery door entry path, no physical fit claim."""
from narrow_merged import *
D=Path('narrow-merged/natural-manifold-successor');P=Path('narrow-merged/original-plate-recess-successor');p=Narrow();L=Layout(width=p.stock_width,back=p.back_y);S=Slack();by=L.battery_y+S.battery_shift_y;h=Hardware()
def ld(path):return cq.importers.importStep(str(path)).val()
b=valid(ld(D/'case.step'),'actual manifold body');c=valid(ld(P/'bottom-cover.step'),'actual original profile cover');d=valid(ld(P/'battery-door.step'),'actual original profile door');sc=ld(P/'all-five-common-SHCS.step');r={'status':'actual latest simplified native manifold + owner original profile cover/door. Static exact geometry and sampled assembly motion; physical fit not certified','case_cover':overlap(b,c),'case_door':overlap(b,d),'cover_door':overlap(c,d),'screw_case':overlap(sc,b),'screw_cover':overlap(sc,c),'screw_door':overlap(sc,d)}
# Full cylindrical envelope of each positive registration boss enters on +Z;
# cover plate stays outside Z>=0 case during approach. Actual case cavity.
bs=cq.Compound.makeCompound([cylinder(h.boss_radius,h.boss_top,x,y,0) for x,y in mounts(p)]);r['cover_vertical_boss_sweep_case_overlap']=overlap(bs,b);print('static and cover approach',r,flush=True)
# Actual door installation in original local hinge datum, transformed to Macro15.
local=d.translate((-L.battery_x,-by,0)).rotate((0,0,0),(0,0,1),90);pivot_y=-27.;pivot_z=1.5
# Crop actual assembly only for performance: all door placements remain inside box.
clip=cq.Solid.makeBox(110,90,60,V(-40,-105,-30));bc=intersect(b,clip);cc=intersect(c,clip)
def sample(angle,dy,dz):
 q=place(local.rotate((0,pivot_y,pivot_z),(1,pivot_y,pivot_z),angle).translate((0,dy,dz)),L.battery_x,by,-90,0);assert cut(q,clip).Volume()<1e-5
 return {'angle_deg':angle,'local_dy':dy,'dz':dz,'case_overlap_mm3':overlap(q,bc),'cover_overlap_mm3':overlap(q,cc)}
# Same prior center native model path as a candidate, independently re-evaluate against actual Macro15, not assume transfer.
r['prior_sample_path_actual']=[]
for a,y,z in [(-10,1,-4),(-10,1,-3),(-10,1,-2),(-10,1,-1),(-10,1,0),(-10,.75,0),(-10,.5,0),(-10,.25,0),(-10,0,0),(-7.5,0,0),(-5,0,0),(-2.5,0,0),(0,0,0)]:
 v=sample(a,y,z);r['prior_sample_path_actual'].append(v);print(v,flush=True)
(D/'actual-combined-mating-and-door-motion.json').write_text(json.dumps(r,indent=2));print('all final actual mating',json.dumps(r,indent=2),flush=True)
