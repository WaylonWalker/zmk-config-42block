"""Exact-coordinate raw binary STL gate, no repair."""
import json,struct,sys
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def audit(path):
 b=Path(path).read_bytes();n=struct.unpack_from('<I',b,80)[0];assert len(b)==84+50*n
 t=np.frombuffer(b,dtype=[('normal','<f4',(3,)),('tri','<f4',(3,3)),('attr','<u2')],offset=84)['tri'].astype('f8')
 assert np.isfinite(t).all() and n>0
 v,ids=np.unique(t.reshape(-1,3),axis=0,return_inverse=True);f=ids.reshape(-1,3)
 dup=n-len(np.unique(np.sort(f,axis=1),axis=0))
 e=f[:,[0,1,1,2,2,0]].reshape(-1,2);canon=np.sort(e,axis=1)
 ue,i,c=np.unique(canon,axis=0,return_inverse=True,return_counts=True)
 wind=np.bincount(i,weights=np.where(e[:,0]<e[:,1],1,-1))
 cross=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);area=np.linalg.norm(cross,axis=1)/2
 comps=connected_components(coo_matrix((np.ones(len(ue)),(ue[:,0],ue[:,1])),shape=(len(v),len(v))).tocsr(),directed=False,return_labels=False)
 vol=float(np.einsum('ij,ij->i',t[:,0],np.cross(t[:,1],t[:,2])).sum()/6)
 base=t[:,:,2].max(axis=1)<1e-6;nz=np.divide(cross[:,2],2*area,out=np.zeros_like(area),where=area>0)
 ang=np.rad2deg(np.arcsin(np.clip(-nz,0,1)));down=(~base)&(nz<-1e-5)
 out=dict(triangles=n,vertices=len(v),duplicate=int(dup),degenerate=int((area==0).sum()),boundary=int((c==1).sum()),nonmanifold=int((c>2).sum()),winding_conflicts=int(((c==2)&(wind!=0)).sum()),components=int(comps),signed_volume_mm3=vol,downward_over_45_mm2=float(area[down&(ang>45.1)].sum()),near_horizontal_roof_mm2=float(area[down&(ang>89)].sum()),scope='exact raw topology and normal screen; not exhaustive crossings or slicer certification')
 out['topology_pass']=(all(out[k]==0 for k in ('duplicate','degenerate','boundary','nonmanifold','winding_conflicts')) and comps==1 and vol>0)
 return out
if __name__=='__main__':
 r=audit(sys.argv[1]);print(json.dumps(r,indent=2));assert r['topology_pass']
