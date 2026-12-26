from drawin_deep import *
import struct,collections,numpy as np
def raw(path):
 data=Path(path).read_bytes();n=struct.unpack_from('<I',data,80)[0];assert len(data)==84+50*n
 verts={};edges=collections.Counter();dirs=collections.Counter();parent=[];deg=0;vol=0
 def root(i):
  while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
  return i
 def vid(v):
  if v not in verts:verts[v]=len(parent);parent.append(len(parent))
  return verts[v]
 for i in range(n):
  t=struct.unpack_from('<12fH',data,84+50*i);p,q,r=tuple(t[3:6]),tuple(t[6:9]),tuple(t[9:12]);a=np.array(p);b=np.array(q);c=np.array(r)
  if np.linalg.norm(np.cross(b-a,c-a))<1e-9:deg+=1
  vol+=float(a@np.cross(b,c))/6
  ids=[vid(v) for v in (p,q,r)]
  for x,y in zip(ids,ids[1:]+ids[:1]):edges[tuple(sorted((x,y)))]+=1;dirs[x,y]+=1;parent[root(x)]=root(y)
 r=dict(triangles=n,degenerate=deg,boundary=sum(v==1 for v in edges.values()),nonmanifold=sum(v>2 for v in edges.values()),winding=sum(dirs[x,y]!=dirs[y,x] for x,y in edges),components=len({root(i) for i in range(len(parent))}),volume=vol)
 r['pass']=not any(r[k] for k in ['degenerate','boundary','nonmanifold','winding']) and r['components']==1 and vol>0
 return r
def rounded(x):return 0. if abs(x)<1e-7 else x
