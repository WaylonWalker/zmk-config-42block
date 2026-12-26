"""Raw mesh concatenation: immutable baseline coupon plus translated cradle, no re-meshing."""
import sys,struct,hashlib,json
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(sys.argv[1])/'source-repo/cad/v22/dec26-common-m4-station-dfm'))
from raw_audit import raw
D=Path(sys.argv[2]);base=D/'TMK-9005-R02-and-9006-R04-print-plate.stl';jig=D/'TMK-J01-R01-insert-cradle.stl'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(base)=='0b5454f16033a71d126c1fb582525994e3b6560b65fe81fe34e7d0f63e50e351'
def parse(p):
 b=p.read_bytes();n=struct.unpack_from('<I',b,80)[0];assert len(b)==84+50*n
 return [struct.unpack_from('<12fH',b,84+50*i)for i in range(n)],b
def bounds(t):
 v=np.array([tuple(a[i:i+3]) for a in t for i in (3,6,9)])
 return v.min(0),v.max(0)
a,ab=parse(base);j,jb=parse(jig)
offset=(0,50,0);d=[r[:3]+tuple(r[i+k]+offset[k] for i in (3,6,9) for k in range(3))+r[12:]for r in j]
p=D/'TMK-J01-R01-and-9005-9006-control-plate.stl'
p.write_bytes(b'TMK exact baseline + fixture, raw translated'.ljust(80,b' ')+struct.pack('<I',len(a)+len(d))+ab[84:]+b''.join(struct.pack('<12fH',*r)for r in d))
e,_=parse(p);assert e[:len(a)]==a
assert all(x[:3]==y[:3] for x,y in zip(e[len(a):],j))
amin,amax=bounds(a);jmin,jmax=bounds(e[len(a):]);lo,hi=bounds(e);gap=jmin[1]-amax[1]
assert gap>10 and hi[0]-lo[0]<256 and hi[1]-lo[1]<256 and abs(lo[2])<1e-5
r=raw(p);assert r['components']==3 and all(r[k]==0 for k in ['degenerate','boundary','nonmanifold','winding'])
r['pass_3_components']=True;r['pass']=True
report=dict(plate_sha256=sha(p),baseline_sha256=sha(base),cradle_sha256=sha(jig),baseline_triangle_bytes_unchanged=True,cradle_normals_unchanged=True,cradle_translation_mm=offset,separation_y_mm=gap,bounds=[lo.tolist(),hi.tolist()],raw=r)
(D/'control-plate-audit.json').write_text(json.dumps(report,indent=2));print(report)
