"""Export STL and separately serialize without exactly zero-area pole triangles.
No tolerance welding, watertight repair, vertex moves, smoothing or hole filling.
The unmodified raw STL is retained as evidence."""
import cadquery as cq, numpy as np,struct,sys
from pathlib import Path
s=cq.importers.importStep(sys.argv[1]).solids().val();assert s.isValid() and len(s.Solids())==1
raw=Path(sys.argv[2]);out=Path(sys.argv[3]);assert raw!=out
s.exportStl(str(raw),tolerance=.015,angularTolerance=.10,relative=False)
d=raw.read_bytes();n=struct.unpack_from('<I',d,80)[0]
a=np.frombuffer(d,offset=84,count=n,dtype=np.dtype([('normal','<f4',(3,)),('v','<f4',(3,3)),('attr','<u2')]))
t=a['v'].astype(float);zero=(np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)==0)
# All excluded entries must have an exactly repeated vertex in the original binary STL.
repeat=np.any(np.stack([np.all(t[:,0]==t[:,1],axis=1),np.all(t[:,1]==t[:,2],axis=1),np.all(t[:,0]==t[:,2],axis=1)],axis=1),axis=1)
assert not np.any(zero&~repeat)
out.write_bytes(d[:80]+struct.pack('<I',int((~zero).sum()))+a[~zero].tobytes())
print('Exact zero-area repeated pole triangles excluded:',int(zero.sum()))
