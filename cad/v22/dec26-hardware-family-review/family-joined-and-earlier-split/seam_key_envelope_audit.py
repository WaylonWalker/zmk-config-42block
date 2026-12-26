"""Native no-import check of each key's switch upper seat vs family seam.
Cap clearance well crossing is expected by original source; report separately.
"""
from family import *
from seat_upper import build as upper
from family_proof import common,placed
from pathlib import Path
import json,math
import cadquery as cq
def main(n):
 t=build_seam(n)
 base=upper()
 # Scope the actual native upper switch geometry below cap clearance datum.
 scope=cq.Solid.makeBox(60,60,20.1,cq.Vector(-30,-30,-10))
 tool=common(base,scope)
 assert tool.isValid()
 rows=[]
 keys=build_layout(n);labels=locations(n)[:len(keys)]
 for i,k in enumerate(keys):
  row=dict(id=labels[i]['source_id'],right_overlap_mm3=0,left_overlap_mm3=0)
  for h in ('right','left'):
   seam=t if h=='right' else t.mirror('YZ')
   u=placed(tool,k,h)
   x=common(seam,u)
   assert x.isValid()
   row[h+'_overlap_mm3']=x.Volume()
  rows.append(row)
  print(n,row,flush=True)
 out=Path('proof')/n;out.mkdir(exist_ok=True,parents=True)
 (out/'seam-upper-seat-audit.json').write_text(json.dumps({'preset':n,'method':'actual native seam tool vs native upper switch seat below z10.1; no cap clearance','rows':rows,'nonzero_overlap_count':sum(r[h+'_overlap_mm3']>1e-6 for r in rows for h in ('right','left')),'max_overlap_mm3':max(r[h+'_overlap_mm3'] for r in rows for h in ('right','left'))},indent=2))
if __name__=='__main__':
 import sys
 main(sys.argv[1])
