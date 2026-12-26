"""Original owner independent contour/void sampling of source thumb row and
column stacked transverse straight sections. Source native path and each
hand's explicit analytic original levels; original meshes only QC, never
operative CAD. Report interior samples and nearest material if appropriate.
"""
import math,json,argparse
import numpy as np
from pathlib import Path
from thumb_stacked_native import SourceStacks
from thumb_column_native import pts as colpts
from thumb_row_native import pts as right_row_pts,ThumbTrace
from row_route_native import Layout,layout,rotate,R,P
a=argparse.ArgumentParser();a.add_argument('--reference-left-stl',required=True,type=Path);a.add_argument('--reference-right-stl',required=True,type=Path);a.add_argument('--reference-center-stl',required=True,type=Path);a.add_argument('--out',required=True,type=Path);args=a.parse_args();args.out.mkdir(parents=True,exist_ok=True);refs={'left':args.reference_left_stl,'right':args.reference_right_stl,'center':args.reference_center_stl}
def mesh(name,side):
 t=np.frombuffer(refs[name].read_bytes()[84:],dtype=[('n','<f4',(3,)),('p','<f4',(3,3)),('a','<u2')])['p'].astype(float);aa=math.radians(-6 if side=='right' else 6);c,s=math.cos(aa),math.sin(aa);x=t[:,:,0].copy();y=t[:,:,1].copy();t[:,:,0]=x*c-y*s;t[:,:,1]=x*s+y*c;return t,t[:,:,1:].min(1),t[:,:,1:].max(1)
def xs(m,y,z):
 t,lo,hi=m;f=(lo[:,0]<y)&(hi[:,0]>y)&(lo[:,1]<z)&(hi[:,1]>z);tt=t[f];p=tt[:,:,1:];a,b,c=p[:,0],p[:,1],p[:,2];u=b-a;v=c-a;d=u[:,0]*v[:,1]-u[:,1]*v[:,0];good=abs(d)>1e-12;tt,a,u,v,d=[q[good] for q in (tt,a,u,v,d)];p0=np.array([y,z])-a;al=(p0[:,0]*v[:,1]-p0[:,1]*v[:,0])/d;be=(u[:,0]*p0[:,1]-u[:,1]*p0[:,0])/d;yes=(al>-1e-9)&(be>-1e-9)&(al+be<1+1e-9);return sorted((tt[:,0,0]+al*(tt[:,1,0]-tt[:,0,0])+be*(tt[:,2,0]-tt[:,0,0]))[yes].tolist())
def source_paths(side):
 p=SourceStacks();sg=-1 if side=='left' else 1;result=[];rp=[(sg*x,y,z) for x,y,z in right_row_pts()];result.append(('row-trunk',rp,p.row_levels))
 for i,k in enumerate(layout()[18:],19):
  x,y=rotate(k['x'],k['y'],-6);yaw=sg*(k['rotation']-6);a=rotate(6.5,7,yaw);b=rotate(6.5,14,yaw);result.append((f'row-branch-{i}',[(sg*x+a[0],y+a[1],.9),(sg*x+b[0],y+b[1],.9)],p.row_levels))
 for c in range(3):result.append((f'column-{c}',colpts(c,side),p.right_column_levels if side=='right' else p.left_column_levels))
 return result
rows=[]
for side in ['right','left']:
 ms={s:mesh(s,side) for s in [side,'center']}
 for name,path,levels in source_paths(side):
  records=[]
  for seg,(aa,bb) in enumerate(zip(path,path[1:])):
   a,b=np.asarray(aa)[:2],np.asarray(bb)[:2];v=b-a;length=np.linalg.norm(v);n=np.array([-v[1],v[0]])/length
   for f in ([.35,.65] if length>4 else [.5]):
    cen=a+v*f
    for z in [.05,.4,.9,1.4,1.8,2.4,2.8]:
     width=max([math.sqrt(1-(z-l)**2) for l in levels if abs(z-l)<1]+[0])
     if width==0:continue
     for q in [-.7,0,.7]:
      x,y=cen+n*(width*q);rays={s:xs(m,y+.000017,z+.000013) for s,m in ms.items()};mat={s:bool(np.searchsorted(t,x)%2) for s,t in rays.items()};odd={s:len(t)%2!=0 for s,t in rays.items()};records.append(dict(segment=seg,f=f,xyz=[float(x),float(y),z],width=width,side_fraction=q,original_material=mat,odd=odd))
  r=dict(side=side,path=name,levels=levels,samples=len(records),material_counts=sum(any(r['original_material'].values()) for r in records),odd_counts=sum(any(r['odd'].values()) for r in records),records=records);rows.append(r);print(side,name,r['material_counts'],r['samples'],'odd',r['odd_counts'],flush=True)
(args.out/'thumb-stacked-original-contour-audit.json').write_text(json.dumps(dict(method='analytical transverse inside-source tube stack at source straight stations, original owner raw parity; excludes most miter corners; no exact BRep certificate',paths=rows),indent=2))
