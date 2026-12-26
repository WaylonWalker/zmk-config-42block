"""Independent exported binary STL audit; no repair, no Sculta substitute.
Noncoplanar directed edge/triangle crossings, excluding shared vertices.
"""
import numpy as np,struct,sys,json
from pathlib import Path
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
p=Path(sys.argv[1]);data=p.read_bytes();n=struct.unpack_from('<I',data,80)[0];assert len(data)==84+50*n
dtype=np.dtype([('normal','<f4',(3,)),('v','<f4',(3,3)),('attr','<u2')])
tri=np.frombuffer(data,offset=84,count=n,dtype=dtype)['v'].astype(np.float64)
# Scope by triangle AABB intersecting requested box (not a mesh repair).
lo0=np.array(list(map(float,sys.argv[3:6])));hi0=np.array(list(map(float,sys.argv[6:9])))
selection=np.all(tri.max(axis=1)>=lo0,axis=1)&np.all(tri.min(axis=1)<=hi0,axis=1)
tri=tri[selection];n=len(tri)
v,ix=np.unique(tri.reshape(-1,3),axis=0,return_inverse=True);f=ix.reshape(-1,3)
area=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)
edge=f[:,[0,1,1,2,2,0]].reshape(-1,2);e=np.sort(edge,axis=1);unq,ii,cnt=np.unique(e,axis=0,return_inverse=True,return_counts=True)
orients=np.bincount(ii,weights=np.where(edge[:,0]<edge[:,1],1,-1),minlength=len(cnt))
graph=coo_matrix((np.ones(len(unq)),(unq[:,0],unq[:,1])),shape=(len(v),len(v)));components=connected_components(graph,directed=False,return_labels=False)
dupes=len(f)-len(np.unique(np.sort(f,axis=1),axis=0))
r={'triangles':n,'vertices_exact_float32':len(v),'zero_area_triangles':int((area<1e-12).sum()),'duplicate_triangles':int(dupes),'boundary_edges':int((cnt==1).sum()),'nonmanifold_edges':int((cnt>2).sum()),'inconsistent_winding_edges':int(((cnt==2)&(orients!=0)).sum()),'components':int(components),'signed_volume_mm3':float(np.einsum('ij,ij->i',tri[:,0],np.cross(tri[:,1],tri[:,2])).sum()/6)}
print(r,flush=True)
# Broad phase using centroid radius buckets, then exact AABB filter.
center=tri.mean(axis=1);radius=np.linalg.norm(tri-center[:,None,:],axis=2).max(axis=1);lo=tri.min(axis=1);hi=tri.max(axis=1);groups=np.digitize(radius,[.05,.1,.2,.4,.8,1.6,3.2,6.4]);chunk=1000;cross=0;tested=0
for g in sorted(set(groups)):
 jj=np.where(groups==g)[0];tree=cKDTree(center[jj]);R=radius[jj].max()
 for off in range(0,n,chunk):
  ids=np.arange(off,min(n,off+chunk));pairs=tree.query_ball_point(center[ids],radius[ids]+R+1e-8)
  sizes=np.array([len(x) for x in pairs]);a=np.repeat(ids,sizes)
  if not len(a):continue
  b=jj[np.concatenate(pairs).astype(int)];good=(a!=b)&np.all((hi[a]+1e-9>=lo[b])&(hi[b]+1e-9>=lo[a]),axis=1)
  a=a[good];b=b[good]
  if not len(a):continue
  good=~np.any(f[a,:,None]==f[b,None,:],axis=(1,2));a=a[good];b=b[good];tested+=len(a)
  A=tri[a];B=tri[b];edge1=B[:,1]-B[:,0];edge2=B[:,2]-B[:,0]
  for k in range(3):
   org=A[:,k];d=A[:,(k+1)%3]-org;h=np.cross(d,edge2);det=np.einsum('ij,ij->i',edge1,h);ok=np.abs(det)>1e-12;inv=np.divide(1.,det,out=np.zeros_like(det),where=ok)
   s=org-B[:,0];u=inv*np.einsum('ij,ij->i',s,h);q=np.cross(s,edge1);v0=inv*np.einsum('ij,ij->i',d,q);tt=inv*np.einsum('ij,ij->i',edge2,q)
   hit=ok&(u>1e-7)&(v0>1e-7)&(u+v0<1-1e-7)&(tt>1e-7)&(tt<1-1e-7);cross+=int(hit.sum())
 print('radius group',int(g),'directed crossing count',cross,flush=True)
r['directed_strict_intersections']=cross;r['directed_aabb_candidate_pairs']=tested;r['scope_bbox_mm']=[lo0.tolist(),hi0.tolist()];r['limitations']='Only triangles with AABB intersecting this box. Boundary edges expected on subset, global topology separately audited. Excludes shared-vertex pairs and coplanar overlaps; not a comprehensive strict certificate.'
Path(sys.argv[2]).write_text(json.dumps(r,indent=2)+'\n');print(r,flush=True)
