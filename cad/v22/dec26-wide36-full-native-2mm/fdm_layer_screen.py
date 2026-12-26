"""Read-only actual raw STL 0.2 mm layer section growth screen.
Exact raw float vertices are never moved. Canonical edge intersections, closed
loops and parity area. Previous section buffered by 0.2 mm for 45° slope; report
unsupported residual area and oriented patch bound. This is planar geometric
screen, not toolpath, adhesion, bridge direction or actual slicer certification.
"""
import argparse,json,struct,math
from pathlib import Path
import numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union

def read(p):
 b=Path(p).read_bytes();n=struct.unpack_from('<I',b,80)[0];assert len(b)==84+50*n;t=np.frombuffer(b,dtype=[('normal','<f4',(3,)),('tri','<f4',(3,3)),('attr','<u2')],offset=84)['tri'].astype(float);v,idx=np.unique(t.reshape(-1,3),axis=0,return_inverse=True);return v,idx.reshape(-1,3),t

def section(v,f,zz,zmin,zmax,z):
 f=f[(zmin<z)&(zmax>z)];n=len(f);assert n
 e=f[:,[0,1,1,2,2,0]].reshape(-1,3,2);e=np.sort(e,axis=2);zh=zz[e];mask=(zh[:,:,0]<z)!=(zh[:,:,1]<z);assert np.all(mask.sum(axis=1)==2),('coplanar vertex at sample',z);e=e[mask];a=v[e[:,0]];b=v[e[:,1]];u=(z-a[:,2])/(b[:,2]-a[:,2]);xy=(a+(b-a)*u[:,None])[:,:2];p,ids=np.unique(xy,axis=0,return_inverse=True);seg=ids.reshape(n,2);d={}
 for i,(a,b) in enumerate(seg):
  assert a!=b,(z,'zero segment');d.setdefault(int(a),[]).append(int(b));d.setdefault(int(b),[]).append(int(a))
 assert all(len(k)==2 for k in d.values()),(z,'section degree',sum(len(k)!=2 for k in d.values()))
 todo=set(d);loops=[]
 while todo:
  a=next(iter(todo));k=a;prev=None;ids=[]
  while True:
   todo.remove(k);ids.append(k);next_=d[k][0] if d[k][0]!=prev else d[k][1];prev,k=k,next_
   if k==a:break
   assert k in todo,('disjoint loop',z)
  q=Polygon(p[ids]);assert q.is_valid and q.area>1e-12,('invalid loop',z,len(ids));loops.append(q)
 # Determine depth by interior representative point relative to larger polygons.
 # Build material with nested signed parity, preserving holes and islands.
 loops.sort(key=lambda a:a.area,reverse=True);s=loops[0]
 for a in loops[1:]:s=s.symmetric_difference(a)
 assert s.is_valid,(z,'invalid final section');return s

def width(q):
 m=q.minimum_rotated_rectangle
 if m.geom_type!='Polygon':return 0.
 xy=np.array(m.exterior.coords);return float(min(np.linalg.norm(np.diff(xy,axis=0),axis=1)))
def polys(q):return [q] if q.geom_type=='Polygon' else [a for a in getattr(q,'geoms',[]) if a.geom_type=='Polygon']
def main():
 a=argparse.ArgumentParser();a.add_argument('stl',type=Path);a.add_argument('--out',type=Path,required=True);a.add_argument('--layer',type=float,default=.2);k=a.parse_args();v,f,t=read(k.stl);floor=float(v[:,2].min());h=k.layer;zv=v[:,2];tf=zv[f];zmin=tf.min(axis=1);zmax=tf.max(axis=1);prior=None;rows=[];fails=[]
 for z in np.arange(floor+h/2+3e-6,float(v[:,2].max()),h):
  try:s=section(v,f,zv,zmin,zmax,float(z))
  except Exception as exc:fails.append(dict(z=float(z),error=repr(exc)));prior=None;continue
  if prior is not None:
   u=s.difference(prior.buffer(h,quad_segs=8));patches=[q for q in polys(u) if q.area>1e-6];r=dict(z_mm=float(z),new_unsupported_area_mm2=float(sum(q.area for q in patches)),patch_count=len(patches),max_conservative_rotated_minor_span_mm=max((width(q) for q in patches),default=0.),largest_patch_area_mm2=max((q.area for q in patches),default=0.));rows.append(r)
  prior=s
 b=t[:,:,2].max(axis=1)<floor+1e-6;n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);area=np.linalg.norm(n,axis=1)/2;nz=np.divide(n[:,2],2*area,out=np.zeros_like(area),where=area>0);down=(nz<-1e-5)&~b;angles=np.rad2deg(np.arcsin(np.clip(-nz,0,1)))
 q=dict(source=k.stl.name,layer_mm=h,sections_failures=fails,comparisons=len(rows),normal_screen=dict(downward_beyond45_mm2=float(area[down&(angles>45.1)].sum()),near_horizontal_roof_mm2=float(area[down&(angles>89)].sum())),max_unsupported_area_layer=max(rows,key=lambda x:x['new_unsupported_area_mm2'])if rows else None,max_patch_span_layer=max(rows,key=lambda x:x['max_conservative_rotated_minor_span_mm'])if rows else None,rows=rows,scope='raw STL exact vertex plane sections and mathematical 45deg layer growth; patch bbox minor width is conservative envelope, not bridge toolpath or physical validation; failed slices retained')
 k.out.write_text(json.dumps(q,indent=2));print('layer comparisons',len(rows),'failed',len(fails),'worst',q['max_patch_span_layer'],flush=True)
if __name__=='__main__':main()
