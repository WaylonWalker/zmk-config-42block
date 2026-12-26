"""Native mechanical reach lower bounds. Positive representative nice!nano source
model (not measured OEM). No electrical connector/polarity/charging assumption.
Owner 78.04mm cable reach includes plug, so use all 78.04 as optimistic length upper bound.
"""
from pathlib import Path
import cadquery as cq,json,math,sys
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from itertools import product
V=cq.Vector
R=Path('..');O=Path('out');O.mkdir(exist_ok=True)
N=R/'recovered-positive-hardware';sys.path.insert(0,str(N.resolve()))
from nrf_v2_refined import Nano,holder_pose
REACH=78.04
# Validated measured pack pose: local tape -Y, exit near +X; paired paths start
# inside tape contact and use z levels 3.1 +/- .605, then rotate -90 and shift.
def locate(p):return (p[1],25-p[0],1+p[2])
def dist(a,b):
 d=BRepExtrema_DistShapeShape(a.wrapped,b.wrapped);d.Perform();assert d.IsDone();p,q=d.PointOnShape1(1),d.PointOnShape2(1);return d.Value(),[p.X(),p.Y(),p.Z()],[q.X(),q.Y(),q.Z()]
def load(p):return cq.importers.importStep(str(p)).val()
def box(s):b=s.BoundingBox();return [b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax]
def mount(s,loc,angle):return s.translate((-180,60,0)).rotate((0,0,0),(0,0,1),angle).translate(loc)
pack=load(R/'center-battery-m4-successor/out-measured-battery/pack-world.step');tape=load(R/'center-battery-m4-successor/out-measured-battery/tape-world.step');board=load(N/'out/nrf-v2-refined/nrf-v2-installed-pcb.step');holder=load(R/'right-controller/positive-holder/out-v4-fit/nrf-holder-native-positioned.step');pocket=load(R/'right-controller/out-v3/controller-positioned.step');points=[locate((13,-21.6,z)) for z in [3.1-.605,3.1+.605]]
# Battery-pad geometric proxies from representative board source; not verified mating or polarity.
p=Nano();term=[]
for x in [-5.3,5.3]:
 t=holder_pose(cq.Vertex.makeVertex(x,15.05,p.board_thickness+.03),p).Center();term.append([t.x,t.y,t.z])
report={'definition':'Euclidean lower bounds only; no path can be shorter, no plug/slack allowance subtracted; assumed cable length <=78.04 including plug, measured by owner','actual_pack_bounds':box(pack),'local_tape_exit_world':points,'original_representative_board_bounds':box(board),'original_source_cavity_bounds':box(pocket),'original_source_holder_bounds':box(holder),'representative_battery_pad_points_world':term,'cases':[]}
# Lower bound from any point of positive measured pack envelope allows even reorientation; if beyond78.04 then no possible orientation.
for name,loc,angle in [('original-right',(180,-60,0),0),('left-rotated',(-180,-60,0),180),('front-right-palm',(135,-108,0),-90),('front-left-palm',(-135,-108,0),-90),('rear-right',(135,77,0),90),('rear-left',(-135,77,0),90),('front-center-conflict',(0,-48,0),-90),('rear-center-conflict',(0,77,0),90)]:
 b=mount(board,loc,angle);h=mount(holder,loc,angle);q=mount(pocket,loc,angle);t=[mount(cq.Vertex.makeVertex(*a),loc,angle).Center() for a in term];row={'name':name,'pcb_bounds':box(b),'holder_bounds':box(h),'cavity_bounds':box(q),'closest_any_pack_to_PCB':[dist(pack,b)[0],dist(pack,b)[1],dist(pack,b)[2]],'closest_any_pack_to_cavity_mm':dist(pack,q)[0],'tape_exit_to_board_min_mm':[dist(cq.Vertex.makeVertex(*a),b)[0]for a in points],'tape_exit_to_representative_pad_mm':[math.dist(a,(v.x,v.y,v.z))for a,v in product(points,t)],'any_pack_to_board_exceeds_78mm':dist(pack,b)[0]>REACH}
 report['cases'].append(row);print(name,row['closest_any_pack_to_PCB'][0],row['tape_exit_to_board_min_mm'],row['tape_exit_to_representative_pad_mm'],flush=True)
# Power holder is a separate known source-compatible mechanical placeholder, not actual switch pinout.
for i in [1,2,3]:
 s=load(R/f'power-holder/out/power-switch-pin-envelope-{i}.step');report.setdefault('switch_pin_placeholder_bounds',[]).append({'pin_envelope':i,'bbox':box(s),'exit_to_body_min_mm':[dist(cq.Vertex.makeVertex(*a),s)[0]for a in points]})
(O/'reach-lower-bounds.json').write_text(json.dumps(report,indent=2))
