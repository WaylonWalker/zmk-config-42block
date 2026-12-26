"""Independent alternative sampled battery-hatch slide/tilt with actual Macro15
installed cover. No geometry alteration; candidate physical installation path.
"""
from narrow_merged import *
D=Path('narrow-merged/natural-manifold-successor');P=Path('narrow-merged/original-plate-recess-successor');p=Narrow();L=Layout(width=p.stock_width,back=p.back_y);S=Slack();by=L.battery_y+S.battery_shift_y
def ld(path):return cq.importers.importStep(str(path)).val()
b=valid(ld(D/'case.step'),'actual body');c=valid(ld(P/'bottom-cover.step'),'actual new cover');d=valid(ld(P/'battery-door.step'),'actual door');local=d.translate((-L.battery_x,-by,0)).rotate((0,0,0),(0,0,1),90);pivot_y=-27.;pivot_z=1.5
# compute exact pose bounds then contain them by construction for all candidates
seq=[(a,.25,0) for a in [-10,-9.375,-8.75,-8.125,-7.5]]+ [(-7.5,y,0) for y in [.1875,.125,.0625,0]]
def pose(a,y,z):return place(local.rotate((0,pivot_y,pivot_z),(1,pivot_y,pivot_z),a).translate((0,y,z)),L.battery_x,by,-90,0)
poses=[pose(*v) for v in seq];bounds=[bbox(x) for x in poses];lo=[min(a[i] for a in bounds)-1 for i in [0,2,4]];hi=[max(a[i] for a in bounds)+1 for i in [1,3,5]];clip=cq.Solid.makeBox(*(hi[i]-lo[i] for i in range(3)),V(*lo));print('actual conservative pose crop',lo,hi,flush=True);bc=intersect(b,clip);cc=intersect(c,clip);rows=[]
for (a,y,z),q in zip(seq,poses):
 v={'angle_deg':a,'local_dy':y,'dz':z,'case_overlap_mm3':overlap(q,bc),'cover_overlap_mm3':overlap(q,cc)};rows.append(v);print(v,flush=True)
(D/'actual-alternate-door-motion.json').write_text(json.dumps({'scope':'actual new cover closed, sampled tilt/slide poses; collision-free continuous path not claimed','rows':rows},indent=2))
