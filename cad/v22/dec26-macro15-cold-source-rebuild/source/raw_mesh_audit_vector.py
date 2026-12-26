"""Independent exact raw binary STL audit using vectorized coordinate identity
and sparse connected components. No tolerance weld/mesh repair."""
import numpy as np,struct,json,sys
from pathlib import Path
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def audit(path):
 p=Path(path);f=p.open('rb');f.seek(80);n=struct.unpack('<I',f.read(4))[0];f.close()
 assert p.stat().st_size==84+50*n
 dt=np.dtype([('normal','<f4',(3,)),('pts','<f4',(3,3)),('attr','<u2')])
 v=np.memmap(p,mode='r',dtype=dt,offset=84,shape=(n,))['pts'];assert np.isfinite(v).all()
 verts,inv=np.unique(v.reshape(-1,3),axis=0,return_inverse=True);ids=inv.reshape(-1,3).astype(np.int64);N=len(verts)
 xyz=v.astype(np.float64);u=xyz[:,1]-xyz[:,0];w=xyz[:,2]-xyz[:,0]
 deg=np.count_nonzero(np.einsum('ij,ij->i',np.cross(u,w),np.cross(u,w))<1e-18)
 sv=np.einsum('ij,ij->i',xyz[:,0],np.cross(xyz[:,1],xyz[:,2])).sum()/6
 a=ids.reshape(-1);b=np.roll(ids,-1,axis=1).reshape(-1)
 low=np.minimum(a,b);high=np.maximum(a,b);e=low*N+high;order=np.argsort(e);e=e[order]
 first=np.r_[0,np.flatnonzero(e[1:]!=e[:-1])+1];counts=np.diff(np.r_[first,len(e)])
 sign=np.where(a[order]<b[order],1,np.where(a[order]>b[order],-1,0))
 winding=np.count_nonzero(np.add.reduceat(sign,first))
 unique=e[first];ii=unique//N;jj=unique%N
 ncc=connected_components(coo_matrix((np.ones(len(ii),np.uint8),(ii,jj)),shape=(N,N)).tocsr(),directed=False,return_labels=False)
 r=dict(triangles=int(n),vertices=N,degenerate=int(deg),boundary_edges=int(np.count_nonzero(counts==1)),nonmanifold_edges=int(np.count_nonzero(counts>2)),winding_conflict_edges=int(winding),connected_components=int(ncc),mesh_signed_volume_mm3=float(sv))
 r['topology_pass']=bool(not any(r[k] for k in ('degenerate','boundary_edges','nonmanifold_edges','winding_conflict_edges')) and ncc==1 and sv>0)
 return r
if __name__=='__main__':
 r=audit(sys.argv[1]);print(json.dumps(r,indent=2));Path(sys.argv[2]).write_text(json.dumps(r,indent=2))
