"""Compare original reference mesh near isolated source top-row K2 junction sliver.
No reference geometry in generator; diagnostic slice only."""
from pathlib import Path
import numpy as np,math,struct,argparse,json
R=Path(__file__).parent
def tri(data):
 n=struct.unpack_from('<I',data,80)[0];t=np.frombuffer(data[84:],dtype=[('n','<f4',(3,)),('p','<f4',(3,3)),('a','<u2')])['p'].astype(float);a=math.radians(-6);c,s=math.cos(a),math.sin(a);x=t[:,:,0].copy();y=t[:,:,1].copy();t[:,:,0]=x*c-y*s;t[:,:,1]=x*s+y*c;return t
t=lo=hi=None
def load_original(path):
 global t,lo,hi
 t=tri(Path(path).read_bytes());lo=t[:,:,1:].min(1);hi=t[:,:,1:].max(1)
def xs(y,z):
 m=(lo[:,0]<=y)&(hi[:,0]>=y)&(lo[:,1]<=z)&(hi[:,1]>=z);tt=t[m];p=tt[:,:,1:];a,b,c=p[:,0],p[:,1],p[:,2];u=b-a;v=c-a;d=u[:,0]*v[:,1]-u[:,1]*v[:,0];valid=abs(d)>1e-12;tt,a,u,v,d=[q[valid] for q in (tt,a,u,v,d)];p0=np.array([y,z])-a;alpha=(p0[:,0]*v[:,1]-p0[:,1]*v[:,0])/d;beta=(u[:,0]*p0[:,1]-u[:,1]*p0[:,0])/d;yes=(alpha>=-1e-9)&(beta>=-1e-9)&(alpha+beta<=1+1e-9)
 return sorted((tt[:,0,0]+alpha*(tt[:,1,0]-tt[:,0,0])+beta*(tt[:,2,0]-tt[:,0,0]))[yes].tolist())
def main():
 a=argparse.ArgumentParser();a.add_argument('--reference-stl',required=True,type=Path);a.add_argument('--out',required=True,type=Path);args=a.parse_args();out=args.out;out.mkdir(parents=True,exist_ok=True);load_original(args.reference_stl)
 rows=[]
 for y in [48.8,49.5,51,52.394213,54,55.4]:
  for z in [.005,.015,.03,.05,.075,.1,.15,.25,.5]:
   a=xs(y,z);local=[x for x in a if 132.5<x<136.7];inside=bool(np.searchsorted(a,134.6229384)%2)
   r=dict(y=y,z=z,intersections_local_x=local,original_has_material_at_sliver_x=inside)
   rows.append(r);print(r,flush=True)
 (out/'source-k2-sliver-reference.json').write_text(json.dumps(dict(method='original source mesh X parity at local sliver centroid/near endpoints; original raw topology imperfect and sub-resolution, not an exact BRep cert',rows=rows),indent=2))
if __name__=='__main__':main()
