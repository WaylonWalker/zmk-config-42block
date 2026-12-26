"""Arrange real direct native raw STL parts in single optional print plates.
Translation only; no mesh repair, scaling, triangulation or topology changes.
Actual combined strict record counts and expected components checked."""
from pathlib import Path
import numpy as np,struct,sys,json
R=Path(__file__).resolve().parent;S=R.parent;D=R/'output'
sys.path.insert(0,str(S/'macro15'));from raw_mesh_audit_vector import audit
dt=np.dtype([('n','<f4',(3,)),('v','<f4',(3,3)),('a','<u2')])
def pack(name,parts,expected):
 arrays=[];report=[]
 for p,xy in parts:
  a=np.fromfile(p,dtype=dt,offset=84);lo=a['v'].min((0,1));hi=a['v'].max((0,1))
  # Same exact translation for every triangle; do not scale or rotate.
  sh=np.array([xy[0]-lo[0],xy[1]-lo[1],-lo[2]],dtype=np.float64)
  a['v']=(a['v'].astype(np.float64)+sh).astype(np.float32)
  arrays.append(a);report.append(dict(part=p.name,translation_mm=sh.tolist(),bounds_mm=[a['v'].min((0,1)).tolist(),a['v'].max((0,1)).tolist()]))
 n=sum(len(a)for a in arrays);f=D/(name+'.stl')
 with f.open('wb')as o:
  o.write(('NATIVE PRINT CALIBRATION '+name).encode().ljust(80,b' '));o.write(struct.pack('<I',n))
  for a in arrays:a.tofile(o)
 q=audit(f);r=dict(expected_components=expected,raw=q,parts=report,multipart_topology_pass=q['connected_components']==expected and not any(q[k] for k in ['degenerate','boundary_edges','nonmanifold_edges','winding_conflict_edges']))
 (D/(name+'-audit.json')).write_text(json.dumps(r,indent=2));print(r,flush=True)
 if not r['multipart_topology_pass']:f.unlink();raise RuntimeError('Arrangement raw defect, use separate actual native files')
P=D
# Actual primary 3 fit tests: 1 switch/coupon, 2 plate/pilot, 1 support gap+1body.
pack('START-HERE-native-fit-plate',[(D/'mx-native-V9a-production-coupon.stl',(0,0)),(D/'m4-native-case-pilot.stl',(32,0)),(D/'m4-native-plate-seat.stl',(55,0)),(P/'gap-0p2-coprint.stl',(32,24))],5)
# Current chosen front assembly/registration (optional second print only).
pack('SECOND-front-lap-fit-plate',[(D/'front-lap-center.stl',(0,0)),(D/'front-lap-side.stl',(34,0))],2)
