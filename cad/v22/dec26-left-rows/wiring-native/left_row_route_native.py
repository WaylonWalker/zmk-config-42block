"""Native asymmetric left source regular row (Sketch46, Sweep17, Fillet12).
The 6-by-4 diagonal and 10mm final vertical replace the right 14mm step.
Transform50 and 51 cancel; their intermediate Boolean20 is suppressed in FS.
Source line/position constraints are reconstructed, round corner transition is
an explicit analytic approximation to source R1 edge blend, as on right."""
from dataclasses import dataclass
import json, math
from row_route_native import R,P,Trace,Layout,layout,rotate,sweep,fastover,load,placing,marker,cq,V
@dataclass(frozen=True)
class LeftTrace(Trace):
 trunk_start_from_first:float=8.
 branch_x:float=6.67
 branch_y:float=6.6
 diagonal_dx:float=6.
 diagonal_dy:float=4.
def pts(p=LeftTrace(),lay=Layout(),row=0):
 x=-lay.shoulder_gap/2+p.trunk_start_from_first;d=lay.pitch;y=row*d+p.behind;z=p.trunk_z
 return [(x,y,z),(x-2*d,y,z),(x-2*d,y+lay.middle_stagger,z),(x-3*d,y+lay.middle_stagger,z),(x-3*d,y+lay.ring_stagger,z),(x-4*d+p.diagonal_dx,y+lay.ring_stagger,z),(x-4*d,y+lay.ring_stagger-p.diagonal_dy,z),(x-4*d,y+lay.pinky_stagger,z),(x-6*d,y+lay.pinky_stagger,z)]
def world(s,lay=Layout()):return s.rotate((0,0,0),(0,0,1),-lay.cluster_yaw)
def row_tools(row,p=LeftTrace(),lay=Layout(),radius=None):
 r=p.diameter/2 if radius is None else radius
 t=world(sweep(pts(p,lay,row),r,p.transition_mode),lay);bs=[]
 for i,k in enumerate(layout(lay)):
  if k['rotation']!=lay.cluster_yaw:continue
  x,y=rotate(k['x'],k['y'],-lay.cluster_yaw);col=round((x-lay.shoulder_gap/2)/lay.pitch)
  if col not in range(6):continue
  st=[0,0,lay.middle_stagger,lay.ring_stagger,lay.pinky_stagger,lay.pinky_stagger][col]
  if abs(y-(row*lay.pitch+st))>1e-6:continue
  b=world(cq.Solid.makeCylinder(r,p.branch_length,V(-x+p.branch_x,y+p.branch_y,p.branch_z),V(0,1,0)),lay);bs.append((i+1,col,b))
 bs.sort(key=lambda r:r[1]);assert len(bs)==6;return t,bs
if __name__=='__main__':
 out=R/'out';native=load(P/'lower-v9a/generated-native-negative.step');ks=layout();cutter=[placing(native,k,'left') for k in ks];rows=[]
 for row in [2,1,0]:
  t,bs=row_tools(row);r=dict(row=row,points=pts(row=row),branches=[],trunk_hits=[],marker_hits=[])
  for k,c,b in bs:
   rr=dict(key=k,col=c,own_socket_mm3=fastover(b,cutter[k-1]),trunk_mm3=fastover(b,t),foreign_hits=[dict(key=i+1,mm3=v) for i,a in enumerate(cutter) if i+1!=k and (v:=fastover(b,a))>1e-8]);r['branches'].append(rr);print(rr,flush=True)
  r['trunk_hits']=[dict(key=i+1,mm3=v) for i,a in enumerate(cutter) if (v:=fastover(t,a))>1e-8]
  r['marker_hits']=[dict(key=i+1,mm3=fastover(t,marker(k,'left'))+sum(fastover(b,marker(k,'left')) for _,_,b in bs)) for i,k in enumerate(ks)]
  assert max(v['mm3'] for v in r['marker_hits'])<1e-9
  rows.append(r);print(r['trunk_hits'],flush=True);(out/'left-row-path-audit.json').write_text(json.dumps(rows,indent=2));cq.exporters.export(t,str(out/f'left-row-{row}-trunk.step'))
  for k,c,b in bs:cq.exporters.export(b,str(out/f'left-row-{row}-branch-{k}.step'))
