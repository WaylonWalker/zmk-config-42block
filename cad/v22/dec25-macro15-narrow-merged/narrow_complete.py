"""Actual all-15 native Merged Macro15 narrow solid candidate. Uses our own
source-generated V9a checkpoints for speed if present; native constructors
fallback. Never imports donor/reference geometry. Full direct source
parametric regeneration retained in this file.
"""
from narrow_merged import *
from raw_mesh_audit import mesh_audit
from battery import rim_outline
p=Narrow();out=Path('narrow-merged/complete');out.mkdir(parents=True,exist_ok=True)
L=Layout(width=p.stock_width,back=p.back_y);S=Slack();bp=Battery();h=Hardware();by=L.battery_y+S.battery_shift_y;ry=L.reset_y+S.reset_shift_y
npath=Path('negative-0.05.step');npath=npath if npath.exists() else Path('../negative-refinement/v9-final-checkpoint/negative-0.05.step')
if npath.exists():n=valid(cq.importers.importStep(str(npath)).val(),'own native V9a source checkpoint')
else:
 from assemble_negative_v9 import build as native_negative
 n=native_negative(marker_diameter=.05)
body=blank(p);well=rounded(98,60,3,10.1,8.9,0,11);body=valid(cut(body,well),'native recessed keywell')
keys=[(x,y) for y in (-8,11,30) for x in (-38,-19,0,19,38)];switches=[n.translate((x,y,0)) for x,y in keys]
stages=[]
def remove(name,*tt):
 global body
 v=body.Volume()
 try:
  q=cut(body,*tt);body=valid(q,name)
  how='native serial-tool boolean' if len(tt)==1 else 'single native multi-tool boolean'
 except Exception:
  if len(tt)==1:raise
  for t in tt:body=valid(cut(body,t),name+' explicit fallback per-tool')
  how='native deterministic per-tool fallback'
 stages.append({'stage':name,'removed_mm3':v-body.Volume(),'valid':True,'method':how});print(stages[-1],flush=True)
for i in range(3):remove('five full native MX row '+str(i+1),*switches[i*5:i*5+5])
cq.exporters.export(body,str(out/'stage-15-native-keys.step'))
t,j=narrow_shared(p);remove('native merged full-depth cavity',t)
hw=native_hardware(p)
for k,a in hw.items():remove(k,a)
cq.exporters.export(body,str(out/'stage-hardware-and-merged-trunk.step'))
cols=[col_guide(x,p) for x in (-38,-19,0,19,38)]
rows=[narrow_row(y,p) for y in (-8,11,30)]
branches=[narrow_branch(x,y,p) for x,y in keys]
routes=cols+rows+branches+service(p)
remove('five 2.1mm column routes',*cols)
remove('three native row traces',*rows)
for i in range(3):remove('five native row branches '+str(i+1),*branches[i*5:i*5+5])
remove('actual front power/reset service routes',*service(p))
cq.exporters.export(body,str(out/'stage-complete-wiring-before-M4.step'))
# Guard checked against actual post-routing native stock before own M4 cut.
# 6mm radius guard includes clearance around 5.25 boss and screw head.
mount_clear=[]
for i,(x,y) in enumerate(mounts(p)):
 g=cylinder(6,12,x,y,0);lost=cut(g,body).Volume()
 mount_clear.append({'xy':[x,y],'outside_or_preexisting_cut_mm3':lost})
 print('M4 guard',mount_clear[-1],flush=True);assert lost<1e-5,(x,y,lost)
 remove('native M4 pilot recess '+str(i+1),new_rear_tool(bp,h).translate((x,y-bp.screw_y,0)))
# Exact original markers, all 15 individual volumes from one native intersection.
marks=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2)) for x,y in keys]
mm=intersect(body,cq.Compound.makeCompound(marks));mv=sorted([z.Volume() for z in mm.Solids()])
ex=math.pi*.025**2*.5;print('markers',len(mv),mv,flush=True)
assert len(mv)==15 and all(abs(v-ex)<1e-10 for v in mv)
cover=blank(p,height=2,bottom=-2,chamfer=False)
dp=place(door(bp,h),L.battery_x,by,-90,0)
dtool=place(cq.Solid.extrudeLinear(rim_outline(bp,bp.seat_clearance,-3),[],V(0,0,4)),L.battery_x,by,-90,0)
cover=valid(cut(cover,dtool,cylinder(6.4,2.2,L.reset_x,ry,-2.1)),'native cover battery and reset access')
for x,y in mounts(p):
 cover=valid(fuse(cover,cylinder(h.boss_radius,h.boss_top,x,y,0)).clean(),'localized M4 cover boss')
 head=cylinder(h.head_access_radius,h.seat_z+2.1,x,y,-2.1);shaft=cylinder(h.pass_radius,h.boss_top-h.seat_z+.2,x,y,h.seat_z-.1)
 cover=valid(cut(cover,head,shaft),'M4 recessed SHCS')
ov={'body_cover':overlap(body,cover),'body_battery_door':overlap(body,dp),'cover_battery_door':overlap(cover,dp)}
print('parts overlap',ov,flush=True);assert max(ov.values())<1e-5
r={'status':'actual native full 15-key narrow merged candidate; physical fit and slicer not certified','parameters':asdict(p),'junction':j,'steps':stages,'M4_guards':mount_clear,'marker_volumes':mv,'expected_marker_volume':ex,'part_overlap_mm3':ov}
for name,s in [('case',body),('bottom-cover',cover),('battery-door',dp)]:
 cq.exporters.export(s,str(out/(name+'.step')));f=out/(name+'-RAW-REVIEW.stl');s.translate((0,0,-s.BoundingBox().zmin)).exportStl(str(f),.025,.1);r[name+'_raw']=mesh_audit(f);print(name,r[name+'_raw'],flush=True)
cq.exporters.export(cq.Compound.makeCompound([body,cover,dp]),str(out/'assembly.step'))
(out/'complete-audit.json').write_text(json.dumps(r,indent=2))
