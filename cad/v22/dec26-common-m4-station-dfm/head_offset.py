"""Actual unchanged cap recess positional margin; no alteration."""
from station import *
p=Station();_,a,b,_=build(p);rows=[]
for d in [0,.05,.10,.14,.15,.20,.25]:
 for hr,name in [(3.5,'nominal7'),(3.61,'max7.22')]:
  q=cyl(hr,p.seat-4,p.seat).fuse(cyl(2,p.seat,p.screw_tip)).clean().translate((d,0,0))
  r=dict(diameter=name,radial_offset=d,plate_overlap=ov(q,a),case_overlap=ov(q,b));rows.append(r);print(r,flush=True)
Path('out/head-offset-geometry.json').write_text(json.dumps(rows,indent=2))
