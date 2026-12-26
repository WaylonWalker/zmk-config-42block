"""Common-grid lower support screen for representative original first, mid,
and rotated thumb key on final all-cut right case, no actual slicing."""
from lower_key_section_support import audit,triangles,R,W,build
import zipfile,json
archive=zipfile.ZipFile(__import__('os').environ['PORTA_REFERENCE_ARCHIVE'])
ref=triangles(archive.read('porta-john-v21/current/inputs/original-right.stl'));can=triangles((R/'lower-v9a-proof/right-lower-21.stl').read_bytes());ks=build()
results={}
for idx in [0,7,18]:
 results[f'right_key_{idx+1}']={}
 for label,tris in [('original',ref),('native',can)]:
  v=audit(tris,ks[idx]);results[f'right_key_{idx+1}'][label]=v;print(idx+1,label,v,flush=True)
(R/'lower-v9a-proof/final-right-support-comparison.json').write_text(json.dumps(dict(method='representative actual all-cut case zones, 0.1mm xy and .2mm layers, common orientation, parity geometry only, not physical slicer; original has additional routing/control features',results=results),indent=2))
