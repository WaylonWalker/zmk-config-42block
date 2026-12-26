"""Left source asymmetric row2 dead terminal trim; last branch unchanged."""
from family import *
from family_proof import common,cut,valid
from pathlib import Path
import sys,json
from dataclasses import replace
sys.path.insert(0,str(Path('../porta-geometry/wiring-native').resolve()));import row_route_native as RR,left_row_route_native as LL
sys.path.insert(0,str(Path('../broad-plate-m4').resolve()));from broad_m4 import socket
p=socket().translate((-136.5,63,0));tr=replace(LL.LeftTrace(),transition_mode='round');lay=Layout();_,bs=LL.row_tools(2,tr);b=[q for k,c,q in bs if c==4][0].translate((16.5,0,0));rows=[]
for trim in [3.,4.,5.,6.,7.,8.]:
 pts=LL.pts(tr,lay,2);x,y,z=pts[-1];pts[-1]=(x+lay.pitch+trim,y,z);t=LL.world(RR.sweep(pts,1.,tr.transition_mode),lay).translate((16.5,0,0));g=LL.world(RR.sweep(pts,1.4,tr.transition_mode),lay).translate((16.5,0,0));q=dict(dead_terminal_trim_mm=trim,last_branch_join_mm3=common(t,b).Volume(),socket_channel_overlap_mm3=common(t,p).Volume(),socket_guard_overlap_mm3=common(g,p).Volume());rows.append(q);print(q,flush=True)
 if max(q['socket_channel_overlap_mm3'],q['socket_guard_overlap_mm3'])<1e-6 and q['last_branch_join_mm3']>1e-3:break
Path('compact-left-terminal-trim.json').write_text(json.dumps(rows,indent=2))
