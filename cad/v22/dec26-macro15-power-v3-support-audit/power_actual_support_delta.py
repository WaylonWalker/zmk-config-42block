"""Actual final power body vs previous cleaned case, 16-direction local added
risk while anchors use complete actual full body. No support generation."""
from support_screen import *
from directional_support import rays
D=Path('narrow-merged/power-harness-successor');P=Path('narrow-merged/clean-ledge-successor')
A=load(P/'case-RAW-REVIEW.stl');B=load(D/'case-RAW-REVIEW.stl')
pix=.15;xs=np.arange(-60.925,58,pix);ys=np.arange(-92.925,58,pix);reg=(xs[None,:]>=-15.5)&(xs[None,:]<=32)&(ys[:,None]>=-78.6)&(ys[:,None]<=-67.3);rows=[];prev_a=prev_b=None
for z in np.arange(.10013,6.5,.2):
 a=mask_at(A,z,xs,ys);b=mask_at(B,z,xs,ys)
 if prev_a is not None:
  ra=a&(distance_transform_edt(~prev_a)*pix>.2+pix/2)&reg;rb=b&(distance_transform_edt(~prev_b)*pix>.2+pix/2)&reg;da=ra&~rb;db=rb&~ra;ix=np.argwhere(db)
  if len(ix): 
   s=rays(prev_b,ix,pix,16);f=np.isfinite(s);r=dict(z_mm=float(z),old_risk_mm2=float(ra.sum()*pix*pix),new_risk_mm2=float(rb.sum()*pix*pix),new_added_mm2=float(db.sum()*pix*pix),old_removed_mm2=float(da.sum()*pix*pix),new_max_16dir_span_mm=float(s[f].max())if f.any()else 0,new_p95_span_mm=float(np.quantile(s[f],.95))if f.any()else 0,new_unbounded_mm2=float((~f).sum()*pix*pix),new_max_previous_distance_mm=float((distance_transform_edt(~prev_b)*pix)[db].max()));rows.append(r);print(r,flush=True)
 prev_a,prev_b=a,b
r=dict(scope='actual native full-body raw comparison, local new power cuts; 16-direction both-side anchor geometry; no slicer/physical proof',pixel_mm=pix,layer_mm=.2,directions=16,added_risk_max_span_mm=max((v['new_max_16dir_span_mm']for v in rows),default=0),added_risk_max_unbounded_mm2=max((v['new_unbounded_mm2']for v in rows),default=0),rows=rows);(D/'independent-power-support-delta.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
