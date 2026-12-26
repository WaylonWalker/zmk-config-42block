"""Deliberate compact joined36 shared physical bottom channel, separate from source U path.
Native Ø2 row mouth branches feed two bottom-open shared trunks and rear crossbar.
Electrical isolation preserved by wire insulation, not inferred CAD. Native 3x
Ø1.0mm wire packing witness, OD design assumption and user actual wire unknown.
"""
from dataclasses import dataclass,asdict
from family import *
from family_proof import common,cut,valid,placed
from compact_screen import hardware,overlap,load,candidate
from compact_route_screen import CR,RR,LL
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse
from pathlib import Path
import math,sys
@dataclass(frozen=True)
class Route:
    inward_per_hand:float=16.5
    shared_x:float=44.
    crossbar_y:float=48.5
    shared_z:float=.25
    shared_radius:float=1.75
    branch_z:float=.9
    branch_radius:float=1.
    wall_guard:float=.4
    wire_od:float=1.
    wire_lane:float=1.1
    wire_z:float=.5

def tube(a,b,r):
    a,b=V(*a),V(*b);d=b-a;assert d.Length>1e-6
    return cq.Solid.makeCylinder(r,d.Length,a,d.normalized())
def network(p=Route(),guard=False):
 d=p.inward_per_hand;sg=p.wall_guard if guard else 0
 ends={1:[],-1:[]};parts=[];ports=[]
 for row in [0,1,2]:
  pts=CR.pts(row,join=True)
  for sign,pt in [(1,pts[0]),(-1,pts[-1])]:
   x,y,_=pt;pt=(x-sign*d,y,p.branch_z);ends[sign].append(pt);to=(sign*p.shared_x,y,p.branch_z)
   parts.append((('right' if sign==1 else 'left')+f'-row{row}-mouth',tube(pt,to,p.branch_radius+sg)));ports.append((sign,row,pt,to))
 for sign,ps in ends.items():
   ymin=min(k[1] for k in ps)-.5;ymax=max(k[1] for k in ps)+.5
   parts.append((('right' if sign==1 else 'left')+'-shared-leg',tube((sign*p.shared_x,ymin,p.shared_z),(sign*p.shared_x,ymax,p.shared_z),p.shared_radius+sg)))
 parts.append(('rear-shared-crossbar',tube((-p.shared_x-.1,p.crossbar_y,p.shared_z),(p.shared_x+.1,p.crossbar_y,p.shared_z),p.shared_radius+sg)))
 # True native connected junction volumes. Circular branches in horizontal source plane.
 s=parts[0][1]._bool_op((parts[0][1],),tuple(q for _,q in parts[1:]),BRepAlgoAPI_Fuse(),parallel=False).clean();assert valid(s)
 return s,parts,ports

def pack(p=Route()):
 # Actual independent insulated wire straight-lane envelopes in shared channel.
 # Each 1mm OD lane separated by .1mm. Tiny crossbar elbows are not claimed as
 # physical bent-wire model, actual wiring trial remains required.
 ws=[]
 for i,k in enumerate([-p.wire_lane,0,p.wire_lane]):
   ws.append((f'crossbar-lane{i}',tube((-p.shared_x+.2,p.crossbar_y+k,p.wire_z),(p.shared_x-.2,p.crossbar_y+k,p.wire_z),p.wire_od/2)))
   for sign in [-1,1]:ws.append((f'leg{sign}-lane{i}',tube((sign*p.shared_x+k,21,p.wire_z),(sign*p.shared_x+k,57,p.wire_z),p.wire_od/2)))
 return ws

def main():
 p=Route();out=Path('shared-route');out.mkdir(exist_ok=True);s,parts,ports=network(p);g,guards,_=network(p,True);base,hw,pos=hardware();zones=[(n,q) for n,t,q in hw]+[('positive_battery',pos)];report={'params':asdict(p),'channel_valid':s.isValid(),'channel_solids':len(s.Solids()),'guard_valid':g.isValid(),'hardware':[],'wire_witness':[],'marker_overlap':[],'mouth_join':[],'native_switch_void_overlap':[]}
 for n,h in zones:
  q=dict(component=n,channel_overlap_mm3=overlap(s,h),guard_overlap_mm3=overlap(g,h));report['hardware'].append(q);print(q,flush=True)
 for n,w in pack(p):
  v=cut(w,s).Volume();report['wire_witness'].append(dict(lane=n,wire_od_mm=p.wire_od,missing_channel_mm3=v));assert v<1e-5
 # Check actual source native full stock at z>=0, allowed .1 mm assembly seam crossing.
 stock=cq.importers.importStep('proof-16.5/narrow36/stock.step').solids().val();above=common(g,cq.Solid.makeBox(400,300,10,V(-200,-150,0)));miss=cut(above,stock).Volume();report['above_floor_guard_outside_native_stock_mm3']=miss
 # Real source row mouths from five-column source axis, rigid shift as keys.
 for sign,row,pt,to in ports:
  mod=RR if sign==1 else LL;tr=RR.Trace() if sign==1 else LL.LeftTrace();t,_=mod.row_tools(row,tr);t=t.translate((-sign*p.inward_per_hand,0,0));v=overlap(s,t);report['mouth_join'].append(dict(hand='right' if sign==1 else 'left',row=row,actual_source_trunk_overlap_mm3=v));assert v>1e-4
 f=candidate(p.inward_per_hand);keys=build_layout(f);T=load('porta-geometry/lower-v9a/generated-native-negative.step');
 # Actual intentional topology marker shoulder cylinder, preserved at each key.
 sys.path.insert(0,str(Path('../porta-geometry').resolve()));from lower_integration_v9 import marker
 for hand in ['right','left']:
  for i,k in enumerate(keys):
   m=marker(k,hand);v=overlap(s,m);report['marker_overlap'].append(dict(hand=hand,key=i+1,channel_mm3=v));assert v<1e-8
   t=placed(T,k,hand);v=overlap(s,t)
   if v>1e-6:report['native_switch_void_overlap'].append(dict(hand=hand,key=i+1,merged_existing_cutter_void_mm3=v))
 # Full source upper retention is never cut: channel z top <=2.0, below marker.
 assert s.BoundingBox().zmax<=2.00001;report['channel_z_bounds_mm']=[s.BoundingBox().zmin,s.BoundingBox().zmax]
 report['status']='actual hardware clearance candidate only; existing wire/column guide merges allowed by owner, no actual physical wire bend, source R1 route finish or full-case sequential cut proof';
 (out/'route-fit.json').write_text(json.dumps(report,indent=2));print('RESULT',report,flush=True)
 cq.exporters.export(s,str(out/'shared-center-route.step'));cq.exporters.export(g,str(out/'shared-center-route-guard.step'))
 assert max([miss]+[max(q['channel_overlap_mm3'],q['guard_overlap_mm3']) for q in report['hardware']])<1e-5
 # Native actual local crossbar proof coupon, bottom open and geometric bridge.
 blank=cq.Solid.makeBox(12,16,6,V(-6,p.crossbar_y-8,0));c=cut(blank,s);assert valid(c);c.exportStl(str(out/'shared-center-route-coupon-RAW.stl'),.025,.1,relative=False)
if __name__=='__main__':main()
