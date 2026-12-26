"""Combine unmodified direct native exported STL triangles into one multipart
STL with case + two intentionally disconnected sacrificial supports. No remesh,
repair, translation, weld or geometry modification. Preserve original case.
"""
from pathlib import Path
import struct,json,hashlib
from raw_mesh_audit_vector import audit
D=Path('narrow-merged/sacrificial-supports')
case=Path('narrow-merged/clean-ledge-successor/case-RAW-REVIEW.stl')
files=[case,D/'support-battery.stl',D/'support-nrf.stl']
out=D/'macro15-case-plus-two-removable-supports.stl'
data=[p.read_bytes() for p in files]
n=[struct.unpack_from('<I',x,80)[0]for x in data]
assert all(len(x)==84+50*k for x,k in zip(data,n))
with out.open('wb')as f:
 f.write(b'MACRO15 NATIVE CASE + TWO DISCONNECTED SACRIFICIAL SUPPORTS'.ljust(80,b' '))
 f.write(struct.pack('<I',sum(n)))
 for x in data:f.write(x[84:])
a=audit(out)
assert a['connected_components']==3 and a['degenerate']==a['boundary_edges']==a['nonmanifold_edges']==a['winding_conflict_edges']==0
r=dict(scope='three disjoint source-native parts preserving coordinates and triangle bytes; expected disconnected components; not a mesh repair or permanent CAD body',parts=[dict(name=p.name,triangles=k,sha256=hashlib.sha256(x).hexdigest()) for p,k,x in zip(files,n,data)],expected_components=3,multipart_topology_pass=True,combined_raw=a)
(D/'coprint-kit-audit.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
