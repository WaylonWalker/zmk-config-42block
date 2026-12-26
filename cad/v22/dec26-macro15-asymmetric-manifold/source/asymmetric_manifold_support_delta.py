"""Compare actual primary and successor raw cross sections across all new
throat-height layers; find newly unsupported cells and real anchor spans."""
from pathlib import Path
from support_screen import *
from directional_support import rays
P=Path('narrow-merged/battery-throat-successor');D=Path('narrow-merged/natural-manifold-asymmetric-successor');a=load(P/'case-RAW-REVIEW.stl');b=load(D/'case-RAW-REVIEW.stl');pix=.15;xs=np.arange(-60+pix/2,58,pix);ys=np.arange(-92+pix/2,58,pix);rows=[];prev_a=prev_b=None
for z in np.arange(.10013,14.7,.2):
 A=mask_at(a,z,xs,ys);B=mask_at(b,z,xs,ys)
 if prev_a is not None:
  ra=A&(distance_transform_edt(~prev_a)*pix>.2+pix/2);rb=B&(distance_transform_edt(~prev_b)*pix>.2+pix/2)
  n=rb&~ra;idx=np.argwhere(n)
  if len(idx):
   s=rays(prev_b,idx,pix,16);f=np.isfinite(s);r={'z_mm':float(z),'new_risk_area_mm2':float(n.sum()*pix*pix),'max_new_shortest_span_mm':float(s[f].max()) if f.any() else None,'new_unbounded_area_mm2':float((~f).sum()*pix*pix),'bbox_xy':[float(xs[idx[:,1].min()]),float(xs[idx[:,1].max()]),float(ys[idx[:,0].min()]),float(ys[idx[:,0].max()])]};rows.append(r);print(r,flush=True)
 prev_a,prev_b=A,B
r={'status':'actual primary vs optional native raw STL geometric raster; newly introduced risk only, no slicer/physical proof','sampled_z_to_mm':14.7,'pixel_mm':pix,'directions':16,'new_max_shortest_span_mm':max((v['max_new_shortest_span_mm'] or 0 for v in rows),default=0),'new_max_unbounded_area_mm2':max((v['new_unbounded_area_mm2'] for v in rows),default=0),'rows':rows};(D/'new-asymmetric-manifold-support.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
