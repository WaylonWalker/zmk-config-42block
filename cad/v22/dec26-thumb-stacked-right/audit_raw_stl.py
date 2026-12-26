"""Raw exact binary STL topology audit; never rewrites file."""
import numpy as np,struct,json,sys
p=sys.argv[1];b=open(p,'rb').read();n=struct.unpack_from('<I',b,80)[0]
assert len(b)==84+50*n
dt=np.dtype([('normal','<f4',(3,)),('tri','<f4',(3,3)),('attr','<u2')])
t=np.frombuffer(b,dt,offset=84)['tri'].astype(np.float64)
v,ids=np.unique(t.reshape(-1,3),axis=0,return_inverse=True);f=ids.reshape(-1,3)
e=f[:,[0,1,1,2,2,0]].reshape(-1,2)
canon=np.sort(e,axis=1);ue,i,c=np.unique(canon,axis=0,return_inverse=True,return_counts=True)
sign=np.where(e[:,0]<e[:,1],1,-1)
winding=np.bincount(i,weights=sign)
area=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)*.5
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
g=coo_matrix((np.ones(len(ue)),(ue[:,0],ue[:,1])),shape=(len(v),len(v))).tocsr()
components=connected_components(g,directed=False,return_labels=False)
out={'triangles':n,'vertices':len(v),'degenerate':int((area==0).sum()),'boundary':int((c==1).sum()),'nonmanifold':int((c>2).sum()),'winding_conflicts':int(((c==2)&(winding!=0)).sum()),'components':int(components),'signed_volume_mm3':float(np.einsum('ij,ij->i',t[:,0],np.cross(t[:,1],t[:,2])).sum()/6)}
print(json.dumps(out,indent=2))
assert out['degenerate']==0 and out['boundary']==0 and out['nonmanifold']==0 and out['winding_conflicts']==0 and components==1 and out['signed_volume_mm3']>0,out
