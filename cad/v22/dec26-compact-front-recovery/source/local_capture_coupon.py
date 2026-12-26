"""Bounded native local capture geometry replay after cloud reset.
Recreate only actual source guides/shoulders/closure (not complete case);
actual source C rail, keeper and round strips. No mesh or full-case claims."""
from compact_front_recovered import *
from pathlib import Path
O=Path('audit')
# Exact original source feature tools. Lower panel trim is same as full build.
front=rr(92,84,5,0,11).intersect(box(-45,-21,-42.1,-40.3,0,11)).cut(poly(USB,-43,-40.20))
roof=rr(92,84,5,11,18).intersect(box(-45,-21,-42.1,-40.3,11,14.3))
lower=[poly(LOW,-39.95,-4.65),poly(mir(LOW),-39.95,-4.65),poly(REAR,-4.65,-2.95),poly(mir(REAR),-4.65,-2.95),front]
upper=[poly(UP,-40.31,-2.95),poly(mir(UP),-40.31,-2.95),roof]
h=Header(mating_face_gap=.75,center_x=-33,first_y=-38.14)
core,keeper,detail=core_and_keeper(h,Sled(top_bar_y=-38.2,mount_y=.1),False)
groups={k:comp(v)for k,v in header_build(h).items()};frame=[core,keeper];metal=groups['female-metal'];fh=groups['female-housing']
r={'scope':'bounded post-reset native replay; actual source frame/keeper/headers and original native feature tools, not full case or physical fit','core':detail,'static':{},'capture':[],'top_entry':[]}
for n,q in [('frame',comp(frame)),('female-metal',metal),('female-housing',fh),('male-metal',groups['male-metal']),('male-housing',groups['male-housing'])]:r['static'][n]={'lower':sum(ov(q,v)for v in lower),'upper':sum(ov(q,v)for v in upper)};print(n,r['static'][n],flush=True)
for axis,sg,dist in [(0,-1,.4),(0,1,.4),(1,-1,.5),(1,1,.4),(2,-1,.35),(2,1,.4)]:
 v=[0.,0.,0.];v[axis]=sg*dist
 a={'axis':axis,'sign':sg,'distance_mm':dist,'frame_contact_mm3':sum(ov(q,s.translate(tuple(v)))for q in lower+upper for s in frame),'female_metal_contact_mm3':sum(ov(q,metal.translate(tuple(v)))for q in lower+upper)}
 r['capture'].append(a);print('capture',a,flush=True)
fixed=comp([*frame,metal,fh])
for dz in [0,.25,.5,1,2,4,8,14]:
 a={'z':dz,'lower_overlap_mm3':sum(ov(v,fixed.translate((0,0,dz)))for v in lower)};r['top_entry'].append(a);print('entry',a,flush=True)
r['local_static_pass']=max(v for a in r['static'].values()for v in a.values())<1e-6
r['local_positive_frame_capture_pass']=all(a['frame_contact_mm3']>1e-5 and a['female_metal_contact_mm3']<1e-6 for a in r['capture'])
r['local_top_entry_pass']=max(a['lower_overlap_mm3']for a in r['top_entry'])<1e-6
(O/'post-reset-local-capture-coupon.json').write_text(json.dumps(r,indent=2))
print('done',r['local_static_pass'],r['local_positive_frame_capture_pass'],r['local_top_entry_pass'],flush=True)
