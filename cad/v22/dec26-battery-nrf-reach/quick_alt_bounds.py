"""Exact AABB separation is conservative lower bound (not shape distance) and representative pads points."""
import json,math,sys
from pathlib import Path
from itertools import product
O=Path('out');R=Path('..');sys.path.insert(0,str((R/'recovered-positive-hardware').resolve()))
import cadquery as cq
from nrf_v2_refined import Nano,holder_pose
V=cq.Vector
p=Nano();terms=[]
for x in [-5.3,5.3]:
 t=holder_pose(cq.Vertex.makeVertex(x,15.05,p.board_thickness+.03),p).Center();terms.append([t.x,t.y,t.z])
board=cq.importers.importStep(str(R/'recovered-positive-hardware/out/nrf-v2-refined/nrf-v2-installed-pcb.step')).val();ba=board.BoundingBox();pack=[-21.75,10.04,1.35,21.75,39.96,7.81];starts=[[-21.6,12,3.495],[-21.6,12,4.705]]
def trans(q,loc,a):
 x,y,z=q;u=x-180;v=y+60;t=math.radians(a);return [u*math.cos(t)-v*math.sin(t)+loc[0],u*math.sin(t)+v*math.cos(t)+loc[1],z+loc[2]]
def bboxdelta(a,b):return math.sqrt(sum(max(0,a[i]-b[i+3],b[i]-a[i+3])**2 for i in range(3)))
locs=[('original-right',(180,-60,0),0),('left-rotated',(-180,-60,0),180),('front-right-palm',(135,-108,0),-90),('front-left-palm',(-135,-108,0),-90),('rear-right',(135,77,0),90),('rear-left',(-135,77,0),90),('front-center-conflict',(0,-48,0),-90),('rear-center-conflict',(0,77,0),90)]
rep=[]
for name,loc,a in locs:
 c=[trans(q,loc,a) for q in product([ba.xmin,ba.xmax],[ba.ymin,ba.ymax],[ba.zmin,ba.zmax])];bb=[min(x[i]for x in c)for i in range(3)]+[max(x[i]for x in c)for i in range(3)];tp=[trans(t,loc,a)for t in terms];v={'name':name,'pcb_aabb_mm':bb,'any_pack_to_board_aabb_lower_mm':bboxdelta(pack,bb),'tape_exit_to_board_aabb_lower_mm':[bboxdelta(q+q,bb)for q in starts],'tape_exit_to_representative_pad_mm':[math.dist(q,t)for q,t in product(starts,tp)],'representative_pad_points':tp};print(v,flush=True);rep.append(v)
(O/'alternative-reach-aabb.json').write_text(json.dumps({'pack_conservative_AABB':pack,'source_note':'AABB lower bound can understate exact distance, never overstate; original source placement conflicts separate native USB audit', 'cases':rep},indent=2))
