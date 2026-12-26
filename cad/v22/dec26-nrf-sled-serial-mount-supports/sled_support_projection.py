from pathlib import Path
import sys
R=Path(__file__).resolve().parent;D=R/'out-capture-gap-v2';P=R/'sled-print-support-v1';sys.path.insert(0,str(R.parent/'macro15'))
from support_screen import *
from directional_support import rays
t=load(D/'sled-main-native-rear-down-PRINT-REVIEW.stl');lo=t.min((0,1));hi=t.max((0,1));pix=.1
xs=np.arange(lo[0]-.95,hi[0]+1,pix);ys=np.arange(lo[1]-.95,hi[1]+1,pix)
z=11.30013;p=mask_at(t,z-.2,xs,ys);c=mask_at(t,z,xs,ys);ii=np.argwhere(c&(distance_transform_edt(~p)*pix>.25));sup=mask_at(load(P/'support-0.stl'),10.99,xs,ys)|mask_at(load(P/'support-1.stl'),10.99,xs,ys)
a=rays(p,ii,pix,16);b=rays(p|sup,ii,pix,16);b[sup[ii[:,0],ii[:,1]]]=0
r={'scope':'actual rear-down roof, explicit .2 gap projected support credit, not slicer or physical test','source_unbounded_mm2':float((~np.isfinite(a)).sum()*pix*pix),'projected_unbounded_mm2':float((~np.isfinite(b)).sum()*pix*pix),'source_max_mm':float(a[np.isfinite(a)].max()) if np.isfinite(a).any()else None,'projected_max_mm':float(b[np.isfinite(b)].max()),'projected_risk_area_mm2':len(ii)*pix*pix}
(P/'projected-support-roof.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
