"""Actual compact service aperture and bottom plate cover over shifted direct M4
access profiles; guards remain separate from actual unresolved rear scarf.
"""
from service_aperture import *
from broad_m4 import bcommon,bcut,vol
import os,sys,json
os.environ['M4_FRONT_RELIEF']='1';root=Path.cwd();j=root.parent/'joint-m4/direct-seam-study';sys.path.insert(0,str(j));os.chdir(j);from integrate_full_direct import front_setup,rear_setup
os.chdir(root);parts=[load(f'out/plate-{i}-M4-service.step') for i in range(2)];ap=aperture();stock=load("../joined-compact36/proof-16.5/narrow36/stock.step");rows=[]
for h in ['left','right']:
 sg=1 if h=='right' else -1
 for station,fn in [('front',front_setup),('rear',rear_setup)]:
  qs=fn(h);access=qs[3].translate((-sg*16.5,0,0));foot=bcommon(bcommon(access,stock),cq.Solid.makeBox(400,300,.05,V(-200,-150,0))).translate((0,0,-1.525));remaining=foot
  for plate in parts:remaining=bcut(remaining,plate)
  r=dict(hand=h,station=station,actual_stock_access_opening_slab_mm3=vol(foot),covered_by_plate_missing_mm3=vol(remaining),missing_bounds=None if not remaining.Solids() else [remaining.BoundingBox().xmin,remaining.BoundingBox().xmax,remaining.BoundingBox().ymin,remaining.BoundingBox().ymax],features=[])
  for n,g in zip(['access','shaft','pilot','insert_guard','bearing_guard','screw','driver','heater'],qs[3:11]):
   g=g.translate((-sg*16.5,0,0));r['features'].append(dict(feature=n,aperture_overlap_mm3=vol(bcommon(ap,g))))
  print(r,flush=True);rows.append(r)
Path('compact-hidden-M4-actual-stock-cover.json').write_text(json.dumps(rows,indent=2));assert max([v['aperture_overlap_mm3'] for r in rows for v in r['features']]+[r['covered_by_plate_missing_mm3'] for r in rows])<1e-6
