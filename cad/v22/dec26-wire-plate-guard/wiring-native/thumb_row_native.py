"""Source right thumb row Sketch48/Sweep21/Transform52, branch sketches49–51.
Actual source constraints pitch19, source thumb angles ±8, six-mm inner and
one-mm outer end extensions, z=.9. Source final R1 edge blend is absent in
sharp native miter interim. Branch local key x offset6.5, y7→14, z=.9 follows
source sketch profile positions and independently measured original axes.
Marker and electrical clearance remain explicit audit, not inferred netlist."""
from dataclasses import dataclass
import math,json
from row_route_native import R,P,Layout,layout,rotate,world,sweep,fastover,load,placing,marker,cq,V
@dataclass(frozen=True)
class ThumbTrace:
 diameter:float=2.
 z:float=.9
 behind:float=-5.
 inner_extension:float=6.
 outer_extension:float=1.
 branch_local_x:float=6.5
 branch_local_start_y:float=7.
 branch_length:float=7.
 mode:str='right'
def pts(p=ThumbTrace(),lay=Layout()):
 mid=lay.shoulder_gap/2+lay.thumb_offset;h=lay.pitch/2;left=mid-h;right=mid+h;y=p.behind;z=p.z
 al=math.radians(lay.outer_thumb_yaw); ar=math.radians(abs(lay.inner_thumb_yaw));a=lay.pitch+p.inner_extension;b=lay.pitch+p.outer_extension
 return [(left-a*math.cos(al),y-a*math.sin(al),z),(left,y,z),(right,y,z),(right+b*math.cos(ar),y-b*math.sin(ar),z)]
def tools(p=ThumbTrace(),lay=Layout(),side='right'):
 path=pts(p,lay);r=p.diameter/2;sign=-1 if side=='left' else 1
 # Left source Sketch52/Transform54 gives the mirrored trunk, but actual
 # switch negative/branch handedness is retained rather than mirrored.
 if side=='left':path=[(-x,y,z) for x,y,z in path]
 t=sweep(path,r,p.mode).rotate((0,0,0),(0,0,1),sign*lay.cluster_yaw);bs=[]
 for i,k in enumerate(layout(lay)[18:],19):
  ang=sign*k['rotation'];bx,by=rotate(p.branch_local_x,p.branch_local_start_y,ang);dx,dy=rotate(0,1,ang);b=cq.Solid.makeCylinder(r,p.branch_length,V(sign*k['x']+bx,k['y']+by,p.z),V(dx,dy,0));bs.append((i,b))
 return t,bs
if __name__=='__main__':
 out=R/'out';p=ThumbTrace();t,bs=tools(p);native=load(P/'lower-v9a/generated-native-negative.step');ks=layout();neg=[placing(native,k,'right') for k in ks];rs=[]
 for k,b in bs:
  r=dict(key=k,own_socket_mm3=fastover(b,neg[k-1]),trunk_overlap_mm3=fastover(t,b),foreign_socket_hits=[dict(key=i+1,mm3=v) for i,n in enumerate(neg) if i+1!=k and (v:=fastover(b,n))>1e-8]);rs.append(r);print(r,flush=True)
 contacts=[dict(key=i+1,mm3=v) for i,n in enumerate(neg) if (v:=fastover(t,n))>1e-8];marks=[dict(key=i+1,mm3=fastover(t,marker(k,'right'))+sum(fastover(b,marker(k,'right')) for _,b in bs)) for i,k in enumerate(ks)];assert max(m['mm3'] for m in marks)==0
 report=dict(points_local=pts(),branches=rs,trunk_socket_contacts=contacts,marker_guard_hits=marks,source='source Sketch48/Sweep21/Transform52; actual original analytic axes audit only; sharp miter interim')
 (out/'right-thumb-row-path-audit.json').write_text(json.dumps(report,indent=2));cq.exporters.export(t,str(out/'right-thumb-row-trunk.step'))
 for k,b in bs:cq.exporters.export(b,str(out/f'right-thumb-row-branch-{k}.step'))
 print(report,flush=True)
