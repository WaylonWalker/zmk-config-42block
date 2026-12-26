"""Exact unchanged native power-harness body + verified two V3 support shells,
same coordinates. Distinct output from prior cleaner-body-only kit."""
from pathlib import Path
from raw_mesh_audit_vector import audit
import struct,json,hashlib
D=Path('narrow-merged/power-harness-successor');P=Path('narrow-merged/sacrificial-supports-v3')
files=[D/'case-RAW-REVIEW.stl',P/'support-battery.stl',P/'support-nrf-v3.stl']
out=D/'power-case-plus-two-V3-removable-supports.stl';data=[p.read_bytes()for p in files];n=[struct.unpack_from('<I',x,80)[0]for x in data];assert all(len(x)==84+50*k for x,k in zip(data,n))
with out.open('wb')as f:
 f.write(b'MACRO15 NATIVE POWER CASE + TWO DISCONNECTED V3 SUPPORTS'.ljust(80,b' '));f.write(struct.pack('<I',sum(n)))
 for x in data:f.write(x[84:])
a=audit(out);assert a['connected_components']==3 and a['degenerate']==a['boundary_edges']==a['nonmanifold_edges']==a['winding_conflict_edges']==0
r=dict(scope='native raw exact triangles unmodified, expected 3 intentionally disconnected shells. Original cutter and body not changed. Single-component helper flag false only due three valid bodies.',parts=[dict(name=p.name,triangles=k,sha256=hashlib.sha256(x).hexdigest())for p,k,x in zip(files,n,data)],expected_components=3,multipart_topology_pass=True,raw=a);(D/'power-V3-coprint-audit.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
