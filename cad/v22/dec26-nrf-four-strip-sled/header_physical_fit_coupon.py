"""Minimal actual 4-contact C-rail mechanical fit and mating-gap gauges.
Test owner's real cheap strips; never print metal representation as hardware."""
from socket_sled_native import *
from pathlib import Path
import json
sys.path.insert(0,str(S/'macro15'));from raw_mesh_audit_vector import audit
D=R/'physical-fit';D.mkdir(exist_ok=True);h=Header(positions=4,center_x=0,first_y=0,mating_face_gap=.75);p=Sled()
x=0;lo=h.female_base-p.shell_z_clearance-p.lip_thickness;hi=h.female_top+p.shell_z_clearance+p.lip_thickness
front=h.ys[0]-h.pitch/2-p.shell_xy_clearance-p.front_stop;end=h.ys[-1]+h.pitch/2+.4
q=rr(p.rail_w,end-front,.16,lo,hi,x,(front+end)/2);px=h.width/2+p.shell_xy_clearance
q=valid(q.cut(box(x-px,x+px,front+p.front_stop,end+1,h.female_base-p.shell_z_clearance,h.female_top+p.shell_z_clearance),box(x-p.lip_slot/2,x+p.lip_slot/2,front+p.front_stop,end+1,h.male_face+.02,hi+.1)).clean(),'native actual 4-position rail section')
def orient(q,n,ax):
 s=q.rotate((0,0,0),ax,90)if ax else q
 b=s.BoundingBox();s=s.translate((0,0,-b.zmin));f=D/(n+'.stl');s.exportStl(str(f),.025,.1,relative=False);a=audit(f);assert a['topology_pass'];return a
r={'scope':'actual native 4-contact rail geometry and simple physical gap gauges. Purchased pin insertion depth and actual housing width unknown.','geometry':asdict(p),'header':asdict(h),'rail_raw_side_orientation':orient(q,'4pin-C-rail-PRINT-REVIEW',(0,1,0))}
cq.exporters.export(q,str(D/'4pin-C-rail.step'))
for gap in [.5,.75,1.0]:
 s=box(-1.3,1.3,-1.27,8.89,0,gap).cut(box(-.7,.7,-1.5,8.25,-.1,gap+.1)).clean();s=valid(s,'open slip-on gap gauge');tag=str(gap).replace('.','p');r['spacer-'+tag]=orient(s,'pin-gap-'+tag+'-PRINT-REVIEW',None);cq.exporters.export(s,str(D/('pin-gap-'+tag+'.step')))
(D/'header-fit-coupon-audit.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
