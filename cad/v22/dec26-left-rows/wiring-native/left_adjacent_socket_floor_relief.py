"""Source-informed native floor continuation at left middle/bottom trunk
crossing previous-row pinky socket (source analytic contact). Source dimensions
from actual native Socket inner wall and source Ø2 trunk. Original reference
independent QC first. No component deletion; source R1 body finish unresolved."""
import math,json,argparse
from pathlib import Path
import numpy as np,cadquery as cq
from left_row_route_native import R,P,LeftTrace,Layout,world,V
from row_route_native import intersect
from socket_profile import Socket

def tool(row,p=LeftTrace(),lay=Layout(),socket=Socket(),include_socket_corner=False):
 assert row in [0,1];r=p.diameter/2;z=p.trunk_z;trunk_x=-lay.shoulder_gap/2+p.trunk_start_from_first-4*lay.pitch;adjacent_key_x=-lay.shoulder_gap/2-4*lay.pitch;inner_plane=adjacent_key_x+socket.right_x-socket.wall;dx=inner_plane-trunk_x;chord=math.sqrt(r*r-z*z);zh=z-math.sqrt(r*r-dx*dx);assert dx>chord and 0<zh<.1
 key_y=(row+1)*lay.pitch+lay.pinky_stagger;ys=key_y+socket.right_y0+socket.wall+socket.inner_r;ye=key_y+socket.right_y1-socket.wall-socket.inner_r;lo=max(ys-(socket.inner_r if include_socket_corner else 0),row*lay.pitch+p.behind+lay.pinky_stagger);hi=min(ye,row*lay.pitch+p.behind);assert hi>lo
 t=world(cq.Solid.makeBox(dx-chord,hi-lo,zh+.1,V(trunk_x+chord,lo,-.1)),lay);assert t.isValid()
 return t,dict(row=row,source_trunk_x=trunk_x,source_trunk_z=z,source_radius=r,source_adjacent_socket_inner_plane_x=inner_plane,source_socket_right_wall=socket.right_x,source_socket_wall_thickness=socket.wall,source_socket_inner_corner_radius=socket.inner_r,source_socket_straight_y=[ys,ye],source_include_rounded_corner=include_socket_corner,source_trunk_common_y=[lo,hi],analytic_crossing_height_z=zh,explicit_local_bounds=[[trunk_x+chord,lo,0],[inner_plane,hi,zh]],method='native source-informed lower gap continuation where original adjacent socket source geometry has no mesh material, not component deletion')

def source_audit(reference_left_stl,reference_center_stl,include_socket_corner=False):
 def mesh(p):
  t=np.frombuffer(Path(p).read_bytes()[84:],dtype=[('n','<f4',(3,)),('p','<f4',(3,3)),('a','<u2')])['p'].astype(float);a=math.radians(6);c,s=math.cos(a),math.sin(a);x=t[:,:,0].copy();y=t[:,:,1].copy();t[:,:,0]=x*c-y*s;t[:,:,1]=x*s+y*c;return t,t[:,:,1:].min(1),t[:,:,1:].max(1)
 def xs(m,y,z):
  t,lo,hi=m;f=(lo[:,0]<y)&(hi[:,0]>y)&(lo[:,1]<z)&(hi[:,1]>z);tt=t[f];p=tt[:,:,1:];a,b,c=p[:,0],p[:,1],p[:,2];u=b-a;v=c-a;d=u[:,0]*v[:,1]-u[:,1]*v[:,0];ok=abs(d)>1e-12;tt,a,u,v,d=[q[ok] for q in (tt,a,u,v,d)];p0=np.array([y,z])-a;al=(p0[:,0]*v[:,1]-p0[:,1]*v[:,0])/d;be=(u[:,0]*p0[:,1]-u[:,1]*p0[:,0])/d;yes=(al>-1e-9)&(be>-1e-9)&(al+be<1+1e-9);return sorted((tt[:,0,0]+al*(tt[:,1,0]-tt[:,0,0])+be*(tt[:,2,0]-tt[:,0,0]))[yes].tolist())
 ms={'left':mesh(reference_left_stl),'center':mesh(reference_center_stl)};rs=[]
 for row in [1,0]:
  _,m=tool(row,include_socket_corner=include_socket_corner);b0,b1=m['explicit_local_bounds'];samples=[]
  for y in np.linspace(b0[1]+.0001,b1[1]-.0001,29):
   for z in np.linspace(.0001,b1[2]-.0001,7):
    rays={n:xs(t,y,z) for n,t in ms.items()}
    for x in np.linspace(b0[0]+.0001,b1[0]-.0001,7):samples.append(dict(x=float(x),y=float(y),z=float(z),original_material={n:bool(np.searchsorted(v,x)%2) for n,v in rays.items()},odd={n:len(v)%2!=0 for n,v in rays.items()}))
  q=dict(row=row,tool=m,sample_count=len(samples),material_count=sum(any(r['original_material'].values()) for r in samples),odd_count=sum(any(r['odd'].values()) for r in samples),samples=samples);rs.append(q);print(row,q['material_count'],q['sample_count'],q['odd_count'],m['explicit_local_bounds'],flush=True)
 (R/'out'/('left-adjacent-socket-floor-relief-corner-original-audit.json' if include_socket_corner else 'left-adjacent-socket-floor-relief-original-audit.json')).write_text(json.dumps(rs,indent=2))
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--reference-left-stl',required=True,type=Path);a.add_argument('--reference-center-stl',required=True,type=Path);a.add_argument('--include-socket-corner',action='store_true');p=a.parse_args();source_audit(p.reference_left_stl,p.reference_center_stl,p.include_socket_corner)
