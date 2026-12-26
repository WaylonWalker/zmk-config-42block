"""Independent exact AABB broadphase for the distal large-triangle bucket.
Same directed noncoplanar edge/triangle intersection criterion as check_stl.py.
Used to finish expensive group8 (>6.4mm centroid radius) without building huge
Python KD radius lists. Other buckets checked separately by original script."""
import numpy as np,struct,json
from pathlib import Path
data=Path('out/center-transverse-RAW-CLEAN-REVIEW.stl').read_bytes();n=struct.unpack_from('<I',data,80)[0]
dtype=np.dtype([('normal','<f4',(3,)),('v','<f4',(3,3)),('attr','<u2')])
tri=np.frombuffer(data,offset=84,count=n,dtype=dtype)['v'].astype(np.float64)
v,ix=np.unique(tri.reshape(-1,3),axis=0,return_inverse=True);f=ix.reshape(-1,3)
center=tri.mean(1);rad=np.linalg.norm(tri-center[:,None,:],axis=2).max(1);jj=np.flatnonzero(rad>=6.4)
lo=tri.min(1);hi=tri.max(1);cross=0;tested=0
for off in range(0,n,512):
 ids=np.arange(off,min(n,off+512))
 good=((hi[ids,0,None]+1e-9>=lo[jj,0])&(hi[jj,0]+1e-9>=lo[ids,0,None]))
 good&=(hi[ids,1,None]+1e-9>=lo[jj,1])&(hi[jj,1]+1e-9>=lo[ids,1,None])
 good&=(hi[ids,2,None]+1e-9>=lo[jj,2])&(hi[jj,2]+1e-9>=lo[ids,2,None])
 aa,bb=np.nonzero(good);a=ids[aa];b=jj[bb]
 good=(a!=b)&~np.any(f[a,:,None]==f[b,None,:],axis=(1,2));a=a[good];b=b[good];tested+=len(a)
 A=tri[a];B=tri[b];e1=B[:,1]-B[:,0];e2=B[:,2]-B[:,0]
 for k in range(3):
  org=A[:,k];d=A[:,(k+1)%3]-org;h=np.cross(d,e2);det=np.einsum('ij,ij->i',e1,h);ok=np.abs(det)>1e-12;inv=np.divide(1.,det,out=np.zeros_like(det),where=ok)
  s=org-B[:,0];u=inv*np.einsum('ij,ij->i',s,h);q=np.cross(s,e1);vv=inv*np.einsum('ij,ij->i',d,q);tt=inv*np.einsum('ij,ij->i',e2,q)
  hit=ok&(u>1e-7)&(vv>1e-7)&(u+vv<1-1e-7)&(tt>1e-7)&(tt<1-1e-7);cross+=int(hit.sum())
 if off%8192==0:print(off,cross,tested,flush=True)
r={'bucket':8,'target_triangles':len(jj),'directed_strict_intersections':cross,'directed_aabb_candidate_pairs':tested,'limitations':'Excludes shared vertices and coplanar overlaps, same numerical criterion as check_stl.py'}
Path('out/center-group8-audit.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
