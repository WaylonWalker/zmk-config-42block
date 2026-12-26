from pathlib import Path
import os,hashlib
import cadquery as cq
from OCP.OSD import OSD_ThreadPool
OSD_ThreadPool.DefaultPool_s().SetNbDefaultThreadsToLaunch(1)
D=Path(os.environ['MATRIX_PROOF_OUTPUT']).resolve();(D/'proof').mkdir(parents=True,exist_ok=True)
source=Path(os.environ['COLD_OUTPUT']).resolve()/'case.step'
assert hashlib.sha256(source.read_bytes()).hexdigest()=='d42b2ea3cb738019084ce65d19fc2cf2a60d1ca8bf65331bf3aff73d614426b9'
s=cq.importers.importStep(str(source)).val();assert s.isValid() and len(s.Solids())==1
q=s.intersect(cq.Solid.makeBox(125,103,19,cq.Vector(-62.5,-44,-.1)))
assert q.isValid() and len(q.Solids())==1
cq.exporters.export(q,str(D/'proof/field-crop.step'))
print('actual cold field crop',q.Volume(),flush=True)
