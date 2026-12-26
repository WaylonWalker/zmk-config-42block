"""Native production STL plus two separate removable support STL bodies;
preserve exact triangle bytes and common coordinate system."""
from pathlib import Path
from raw_mesh_audit_vector import audit
import struct,json,hashlib,argparse
A=argparse.ArgumentParser();A.add_argument('--case',type=Path,default=Path('narrow-merged/clean-ledge-successor/case-RAW-REVIEW.stl'));a=A.parse_args()
D=Path('narrow-merged/sacrificial-supports-v3');files=[a.case,D/'support-battery.stl',D/'support-nrf-v3.stl'];out=D/'macro15-case-plus-two-removable-supports-v3.stl'
data=[p.read_bytes()for p in files];n=[struct.unpack_from('<I',x,80)[0]for x in data]
assert all(len(x)==84+50*k for x,k in zip(data,n))
with out.open('wb')as f:
 f.write(b'MACRO15 NATIVE CASE + TWO DISCONNECTED SACRIFICIAL SUPPORTS V3'.ljust(80,b' '));f.write(struct.pack('<I',sum(n)))
 for x in data:f.write(x[84:])
r=audit(out);assert r['connected_components']==3 and r['degenerate']==r['boundary_edges']==r['nonmanifold_edges']==r['winding_conflict_edges']==0
(D/'coprint-kit-v3-audit.json').write_text(json.dumps(dict(parts=[dict(name=p.name,triangles=k,sha256=hashlib.sha256(x).hexdigest())for p,k,x in zip(files,n,data)],expected_components=3,multipart_topology_pass=True,raw=r,scope='exact three separate bodies; raw helper topology_pass false only because it expects one connected component'),indent=2));print(r,flush=True)
