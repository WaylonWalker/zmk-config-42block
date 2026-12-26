"""Focused direct front M4 exact guard on actual source transverse groove; no full stock clip prerequisite."""
from pathlib import Path
import sys,json,math,cadquery as cq
R=Path('..');P=R/'porta-geometry';W=P/'wiring-native/out';J=R/'joint-m4/direct-seam-study';sys.path[:0]=[str((P/'lower-v9a').resolve()),str(W.parent.resolve()),str(J.resolve())];from serial_ops import intersect
from direct_scarf import Joint,cyl,cutters
from screen_direct import seam_point,trans
V=cq.Vector
g=cq.importers.importStep(str(W/'source-front-transverse-groove-tool.step')).val();x,y,a=seam_point(-42.5);p=Joint(slope=.84,z_cross=12.5,body_z=23,shaft_r=2.5,access_r=4.1,peak_x_shift=3.2);ts=[trans(cyl(p,p.insert_face,p.insert_od/2+p.wall,p.insert_len),x,y,a)]+[trans(q,x,y,a)for q in cutters(p)];r=[]
for side in [1,-1]:
 for j,t in enumerate(ts):
  q=t if side==1 else t.mirror('YZ');c=intersect(g,q);v=c.Volume();row={'side':side,'guard_index':j,'source_groove_overlap_mm3':v,'valid':c.isValid()};r.append(row);print(row,flush=True)
Path('out/front-groove-fast-direct-m4.json').write_text(json.dumps(r,indent=2))
