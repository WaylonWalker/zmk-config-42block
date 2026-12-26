"""Native reconstruction of source right regular row channels (FS Sketch43/44).
Exact source line dimensions, Ø2, transform40/41 and pattern11/12. Onshape R1
fillet on sweep mid-cap edges fails OCC (recorded probe); default native round
corner transition retains original straight centerline constraints, not exact
Parasolid edge blend. No reference shapes consumed. Provisional geometric net.
"""
from pathlib import Path
from dataclasses import dataclass,asdict
import cadquery as cq,math,json,sys
R=Path(__file__).resolve().parent;P=R.parent
sys.path.insert(0,str(P))
sys.path.insert(0,str(P/'lower-v9a'))
from layout_exact import Layout,build as layout,rotate
from serial_ops import cut,intersect,fuse
from lower_integration_v9 import load,placing,marker
V=cq.Vector
@dataclass(frozen=True)
class Trace:
 diameter:float=2.
 trunk_z:float=.9
 behind:float=14.
 trunk_start_from_first:float=-10.8
 branch_z:float=.8
 branch_x:float=6.9
 branch_y:float=6.68
 branch_length:float=7.
 source_corner_fillet:float=1.
 transition_mode:str='round'
 preferred_wall:float=.8
 minimum_wall:float=.4
def pts(p=Trace(),lay=Layout(),row=0):
 x=lay.shoulder_gap/2+p.trunk_start_from_first;d=lay.pitch;y=row*d+p.behind;z=p.trunk_z
 return [(x,y,z),(x+2*d,y,z),(x+2*d,y+lay.middle_stagger,z),(x+3*d,y+lay.middle_stagger,z),(x+3*d,y+lay.ring_stagger,z),(x+4*d,y+lay.ring_stagger,z),(x+4*d,y+lay.pinky_stagger,z),(x+6*d,y+lay.pinky_stagger,z)]
def sweep(pnts,r,mode='round'):
 w=cq.Wire.assembleEdges([cq.Edge.makeLine(V(*a),V(*b)) for a,b in zip(pnts,pnts[1:])]);u=(V(*pnts[1])-V(*pnts[0])).normalized()
 s=cq.Solid.sweep(cq.Wire.makeCircle(r,V(*pnts[0]),u),[],w,makeSolid=True,isFrenet=False,transitionMode=mode)
 assert s.isValid() and len(s.Solids())==1
 return s
def world(s,lay=Layout()):return s.rotate((0,0,0),(0,0,1),lay.cluster_yaw)
def row_tools(row,p=Trace(),lay=Layout(),radius=None):
 r=p.diameter/2 if radius is None else radius
 trunk=world(sweep(pts(p,lay,row),r,p.transition_mode),lay)
 keys=layout(lay);matches=[]
 for i,k in enumerate(keys):
  # local orientation exactly source regular cluster yaw; identify row
  if k['rotation']!=lay.cluster_yaw:continue
  x,y=rotate(k['x'],k['y'],-lay.cluster_yaw)
  col=round((x-lay.shoulder_gap/2)/lay.pitch)
  if col not in range(6):continue
  st=[0,0,lay.middle_stagger,lay.ring_stagger,lay.pinky_stagger,lay.pinky_stagger][col]
  if abs(y-(row*lay.pitch+st))>1e-6:continue
  bx=x+p.branch_x;by=y+p.branch_y
  b=world(cq.Solid.makeCylinder(r,p.branch_length,V(bx,by,p.branch_z),V(0,1,0)),lay)
  matches.append((i+1,col,b))
 matches.sort(key=lambda x:x[1]);assert len(matches)==6,matches
 return trunk,matches
def fastover(a,b):
 A,B=a.BoundingBox(),b.BoundingBox()
 if A.xmax<B.xmin or A.xmin>B.xmax or A.ymax<B.ymin or A.ymin>B.ymax or A.zmax<B.zmin or A.zmin>B.zmax:return 0.
 return intersect(a,b).Volume()
def audit_row(row,p=Trace(),lay=Layout()):
 native=load(P/'lower-v9a/generated-native-negative.step')
 ks=layout(lay);tools=[placing(native,k,'right') for k in ks]
 trunk,branches=row_tools(row,p,lay)
 relations=[]
 for key,col,b in branches:
  own=fastover(b,tools[key-1]);foreign=[dict(key=i+1,volume_mm3=v) for i,t in enumerate(tools) if i+1!=key and (v:=fastover(b,t))>1e-8]
  r=dict(key=key,column=col,expected_socket_mm3=own,trunk_overlap_mm3=fastover(b,trunk),foreign_socket_overlap=foreign)
  relations.append(r);print('branch',row,r,flush=True)
 trunk_hits=[dict(key=i+1,volume_mm3=v) for i,t in enumerate(tools) if (v:=fastover(trunk,t))>1e-8]
 print('trunk hits',row,trunk_hits,flush=True)
 # exact marker keepouts (entire .05 cylinder through shoulder, not structural)
 m=[dict(key=i+1,volume_mm3=fastover(trunk,marker(k,'right'))+sum(fastover(b,marker(k,'right')) for _,_,b in branches)) for i,k in enumerate(ks)]
 assert max(x['volume_mm3'] for x in m)<1e-9
 # guard envelope excluding deliberately joined branch channels; compute true
 # clearance to all switch cavities in source right row, flag any overlaps.
 g,gb=row_tools(row,p,lay,radius=p.diameter/2+p.preferred_wall)
 gh=[dict(key=i+1,volume_mm3=v) for i,t in enumerate(tools) if (v:=fastover(g,t))>1e-8]
 g2,_=row_tools(row,p,lay,radius=p.diameter/2+p.minimum_wall)
 gh2=[dict(key=i+1,volume_mm3=v) for i,t in enumerate(tools) if (v:=fastover(g2,t))>1e-8]
 print('guard hits',row,gh,gh2,flush=True)
 result=dict(row=row,params=asdict(p),trunk_points_local=pts(p,lay,row),branches=relations,trunk_hits=trunk_hits,marker_hits=m,guard_preferred_hits=gh,guard_minimum_hits=gh2,source='FS Sketch43 line constraints, Sketch44 Ø2, Sweep16, Transform40 x−10.8,y14,z.9; Sketch45/Extrude12 length7, Transform41 x6.9,y6.68,z.8; native round sweep corner approximation because source R1 full edge fillet failed OCC')
 return trunk,branches,result
if __name__=='__main__':
 out=R/'out';out.mkdir(exist_ok=True)
 rows=[]
 for row in [2,1,0]:
  t,b,r=audit_row(row);rows.append(r);(out/'row-path-guard-audit.json').write_text(json.dumps(rows,indent=2))
  cq.exporters.export(t,str(out/f'right-row-{row}-trunk.step'))
  for k,c,shape in b:cq.exporters.export(shape,str(out/f'right-row-{row}-branch-{k}.step'))
