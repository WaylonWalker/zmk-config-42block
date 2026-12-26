"""Native compact five-column source regular trunk/branch tools. Source unchanged
except removed outermost sixth column and exact approved dead terminal trims
for compact outboard rear M4 socket. Physical wire witnesses separate.
"""
from family import *
from family_proof import valid,common,cut
from pathlib import Path
from dataclasses import dataclass,replace,asdict
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse
import sys,json
sys.path.insert(0,str(Path('../porta-geometry/wiring-native').resolve()));import row_route_native as RR,left_row_route_native as LL
@dataclass(frozen=True)
class CompactRows:
 inward_mm:float=16.5
 right_rear_dead_trim_mm:float=1.
 left_rear_dead_trim_mm:float=4.
 diameter_mm:float=2.
 guard_mm:float=.4

def build(hand,row,p=CompactRows(),guard=False):
 sg=1 if hand=='right' else -1;mod=RR if sg==1 else LL;tr=replace(RR.Trace() if sg==1 else LL.LeftTrace(),transition_mode='right' if sg==1 else 'round');lay=Layout();pts=mod.pts(tr,lay,row);x,y,z=pts[-1];dead=(p.right_rear_dead_trim_mm if sg==1 else p.left_rear_dead_trim_mm) if row==2 else 0.;pts[-1]=(x-sg*(lay.pitch+dead),y,z);r=p.diameter_mm/2+(p.guard_mm if guard else 0.);world=lambda q:mod.world(q,lay).translate((-sg*p.inward_mm,0,0));t=world(RR.sweep(pts,r,tr.transition_mode));_,bb=mod.row_tools(row,tr,radius=r);branches=[(k,col,b.translate((-sg*p.inward_mm,0,0))) for k,col,b in bb if col!=5];vs=[dict(source_key=k,col=col,trunk_join_mm3=common(b,t).Volume()) for k,col,b in branches];assert min(q['trunk_join_mm3'] for q in vs)>1e-5
 s=t._bool_op((t,),tuple(b for _,_,b in branches),BRepAlgoAPI_Fuse(),parallel=False).clean();assert valid(s);return s,dict(hand=hand,row=row,dead_terminal_trim_mm=dead,branches=vs,solids=len(s.Solids()),valid=s.isValid())
if __name__=='__main__':
 from compact_screen import overlap,load
 sys.path.insert(0,str(Path('../broad-plate-m4').resolve()));from broad_m4 import socket
 out=Path('compact-regular-rows');out.mkdir(exist_ok=True);rows=[]
 for h in ['right','left']:
  sg=1 if h=='right' else -1
  for row in [0,1,2]:
   s,q=build(h,row);g,_=build(h,row,guard=True);p=socket().translate((sg*136.5,63,0));q.update(rear_M4_socket_overlap_mm3=overlap(s,p),rear_M4_guard_overlap_mm3=overlap(g,p));assert max(q['rear_M4_socket_overlap_mm3'],q['rear_M4_guard_overlap_mm3'])<1e-7;print(q,flush=True);rows.append(q);cq.exporters.export(s,str(out/f'{h}-row-{row}.step'));cq.exporters.export(g,str(out/f'{h}-row-{row}-guard.step'));(out/'proof.json').write_text(json.dumps(dict(parameters=asdict(CompactRows()),rows=rows),indent=2))
