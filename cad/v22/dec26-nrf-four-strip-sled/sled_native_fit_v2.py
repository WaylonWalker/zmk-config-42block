"""Prove actual native removable sled at fixed Macro15/reference13 PCB and USB
datum, exact latest local case. New local M4 collars are separate native
source mount candidate, not full body or matrix reroute."""
from socket_sled_native_v2 import *
from pathlib import Path
import sys,json,math
R=Path(__file__).resolve().parent;S=R.parent;M=S/'macro15';D=R/'out-capture-gap-v2'
sys.path.insert(0,str(M));from raw_mesh_audit_vector import audit
from native_internal_m4_mounts import InternalM4,pilot
sys.path.insert(0,str(M/'hardware'));from nrf_holder import posts,Holder
sys.path.insert(0,str(S/'joint-m4/direct-seam-study'));from m4_shcs import M4,positive,pose
def ld(p):return cq.importers.importStep(str(p)).val()
def v(a):return sum(x.Volume()for x in a.Solids())
def co(a,b):
 if not a.Solids()or not b.Solids():return 0.
 aa=a.BoundingBox();bb=b.BoundingBox()
 if aa.xmax<bb.xmin or aa.xmin>bb.xmax or aa.ymax<bb.ymin or aa.ymin>bb.ymax or aa.zmax<bb.zmin or aa.zmin>bb.zmax:return 0.
 return v(a.intersect(b))
def comp(a):return cq.Compound.makeCompound(a)
def report(q):b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def save(q,n):
 cq.exporters.export(q,str(D/(n+'.step')));f=D/(n+'.stl');q.exportStl(str(f),.025,.1,relative=False);return audit(f)
h=Header(mating_face_gap=.75);p=Sled();ip=InternalM4()
main=ld(D/'sled-main-native.step');keeper=ld(D/'sled-keeper-native.step')
a={k:ld(D/(k+'.step'))for k in ['male-housing','female-housing','male-metal','female-metal']}
B={k:ld(M/'power-harness/reference13'/('ref13-macro-'+k+'.step'))for k in ['pcb','gold','metal','chip','cream']}
board=comp(list(B.values()));male=comp([a['male-housing'],a['male-metal']]);female=comp([a['female-housing'],a['female-metal']]);moving=comp([board,male]);stationary=comp([main,keeper,female])
C=ld(M/'mechanical-assembly-review/latest-controller-local-case.step')
cover=ld(M/'mechanical-assembly-review/internal-m4-native-candidate/reset-cover-positive-capture.step')
# Fill only exact original source post voids and the explicitly new nominal
# 1mm insert-wall reinforcement collars. Geometric old source upper/nRF
# body remains same elsewhere. Topology/printing actual full case pending.
axes=[(-47,-48.9),(-25,-48.9)]
oldposts=[q.rotate((0,0,0),(0,0,1),-90).translate((-36,-91,0))for q in posts(Holder())]
collars=[cq.Solid.makeCylinder(ip.insert_radius+ip.guard_wall,ip.insert_length+.05,V(x,y,ip.nrf_top))for x,y in axes]
pilots=[pilot(ip,x,y,ip.nrf_top,ip.nrf_insert_depth)for x,y in axes]
newcase=C.fuse(*oldposts,*collars).cut(*pilots).clean();assert newcase.isValid()
r={'scope':'actual latest source local nRF case and provisional multi-part round header/PCB stack. Rigid mechanical geometry only, not purchased connector contact/USB physical fit or full body changes','native_sled_params':asdict(p),'header_params':asdict(h),'bounds':{k:report(q)for k,q in {'main':main,'keeper':keeper,'board_male':moving,'female':female}.items()},'stack':{'male_top':h.male_face,'female_base':h.female_base,'female_top':h.female_top,'tail_tip':h.tail_tip,'inserted_nominal_mm':h.male_mating-h.mating_face_gap},'actual_interferences':{},'candidate_mounts':[]}
parts={'main':main,'keeper':keeper,'female_housing':a['female-housing'],'female_metal':a['female-metal'],'male_housing':a['male-housing'],'male_metal':a['male-metal'],'pcb':board}
for k,q in parts.items():r['actual_interferences'][k]={'original_case':co(q,C),'candidate_local_case':co(q,newcase),'cover':co(q,cover)}
r['pairwise']={x+'/'+y:co(parts[x],parts[y])for x,y in [('main','keeper'),('main','female_housing'),('main','female_metal'),('keeper','female_housing'),('keeper','female_metal'),('main','male_housing'),('main','male_metal'),('keeper','male_housing'),('keeper','male_metal'),('main','pcb'),('keeper','pcb'),('female_housing','pcb'),('female_metal','pcb'),('male_housing','pcb'),('male_metal','pcb')]}
r['male_metal_dielectric_PCB_overlap_mm3']=co(a['male-metal'],B['pcb']);r['male_metal_gold_pad_overlap_mm3']=co(a['male-metal'],B['gold'])
r['candidate_case_added_outside_post_collar_mm3']=v(newcase.cut(C).cut(comp(oldposts+collars)));r['candidate_case_removed_outside_new_pilot_mm3']=v(C.cut(newcase).cut(comp(pilots)))
print('STATIC',json.dumps(r,indent=2),flush=True);(D/'sled-fit-progress.json').write_text(json.dumps(r,indent=2))
sm=positive(M4(),False)
for (x,y),n in zip(axes,pilots):
 screw=pose(sm,(x,y,p.mount_seat),(0,0,1));ring=cq.Solid.makeCylinder(ip.insert_radius+ip.guard_wall,ip.insert_length,V(x,y,ip.nrf_top)).cut(cq.Solid.makeCylinder(ip.pilot_radius,ip.insert_length,V(x,y,ip.nrf_top)))
 g={'xy':[x,y],'case_overlap_mm3':co(screw,newcase),'main_overlap_mm3':co(screw,main),'keeper_overlap_mm3':co(screw,keeper),'board_male_overlap_mm3':co(screw,moving),'female_overlap_mm3':co(screw,female),'cover_overlap_mm3':co(screw,cover),'insert_ring_missing_mm3':v(ring.cut(newcase)),'nominal_engagement_mm':min(p.mount_seat+8,ip.nrf_top+ip.insert_length)-ip.nrf_top,'head_recess_mm':p.mount_seat-p.mount_bottom-4};r['candidate_mounts'].append(g);print('M4',g,flush=True);cq.exporters.export(screw,str(D/f'sled-M4-{x}.step'))
r['main_raw']=save(main,'sled-main-native-direct');r['keeper_raw']=save(keeper,'sled-keeper-native-direct');r['new_case_crop_raw']=save(newcase,'sled-M4-reinforced-case-crop')
# Continuous exact conservative housing/metal-end slide clearance by source
# full swept boxes in same guide, then actual native sample checks.
r['female_strip_samples']=[];r['female_slide_conservative_envelope']=[] 
for x in h.xs:
 shell=comp([q for q in a['female-housing'].Solids()if abs(q.Center().x-x)<.1]);metal=comp([q for q in a['female-metal'].Solids()if abs(q.Center().x-x)<.1]);strip=comp([shell,metal])
 sw=box(x-h.width/2,x+h.width/2,h.ys[0]-h.pitch/2,h.ys[-1]+h.pitch/2+36,h.female_base,h.female_top)
 tail=box(x-h.male_pin_d/2-.12,x+h.male_pin_d/2+.12,h.ys[0]-.40,h.ys[-1]+36+.40,h.female_top,h.tail_tip)
 r['female_slide_conservative_envelope'].append({'x':x,'plastic_sweep_main_overlap_mm3':co(main,sw),'tail_sweep_main_overlap_mm3':co(main,tail)})
 for d in [36,30,24,18,12,6,3,1,0]:
  z={'x':x,'slide_from_rear_mm':d,'main_overlap_mm3':co(main,strip.translate((0,d,0)))};r['female_strip_samples'].append(z)
print('female strip',r['female_slide_conservative_envelope'],flush=True)
r['keeper_insertion_samples']=[{'dz':dz,'main_overlap':co(keeper.translate((0,0,dz)),main),'female_overlap':co(keeper.translate((0,0,dz)),female)}for dz in [5,3,2,1,.5,0]]
r['female_positive_capture_downward_test_mm3']=co(main,female.translate((0,0,-.1)))
r['female_positive_capture_upward_test_mm3']=co(main,female.translate((0,0,.2)))
r['female_positive_capture_rearward_test_mm3']=co(keeper,female.translate((0,.3,0)))
print('keeper/capture',r['keeper_insertion_samples'],r['female_positive_capture_downward_test_mm3'],r['female_positive_capture_upward_test_mm3'],r['female_positive_capture_rearward_test_mm3'],flush=True)
r['board_removal_samples']=[]
for dz in [0,-.25,-.5,-1,-1.5,-1.95,-2.25,-2.5,-3,-4,-5,-6,-8,-10]:
 q=moving.translate((0,0,dz));t={'dz':dz,'case_overlap_mm3':co(q,newcase),'fixed_sled_overlap_mm3':co(q,stationary)};r['board_removal_samples'].append(t);print('board',t,flush=True)
(D/'native-sled-fit-audit.json').write_text(json.dumps(r,indent=2))
