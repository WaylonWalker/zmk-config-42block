from support_screen import *
from directional_support import rays
D=Path('narrow-merged/clean-ledge-successor')
A=load(D/'old-crop.stl');B=load(D/'new-crop.stl')
pix=.15;xs=np.arange(-59.9,-19,pix);ys=np.arange(-63.9,-19,pix);old=None;new=None;rows=[]
for z in np.arange(.1+.00013,14.6,.2):
 a=mask_at(A,z,xs,ys);b=mask_at(B,z,xs,ys)
 if old is not None:
  ra=a&(distance_transform_edt(~old)*pix>.2+pix/2);rb=b&(distance_transform_edt(~new)*pix>.2+pix/2)
  # restrict comparison to actual marked region, while retain surrounding anchors.
  reg=(xs[None,:]>=-54.2)&(xs[None,:]<=-23.8)&(ys[:,None]>=-54.2)&(ys[:,None]<=-26.5)
  va=ra&reg;vb=rb&reg;na=va&~vb;nb=vb&~va
  if va.any()or vb.any():
   ix=np.argwhere(vb);aix=np.argwhere(va);aa=rays(old,aix,pix,16);bb=rays(new,ix,pix,16)
   af=np.isfinite(aa);bf=np.isfinite(bb)
   r=dict(z_mm=float(z),old_risk_mm2=float(va.sum()*pix*pix),new_risk_mm2=float(vb.sum()*pix*pix),old_removed_risk_mm2=float(na.sum()*pix*pix),new_added_risk_mm2=float(nb.sum()*pix*pix),old_max_span_mm=float(aa[af].max())if af.any()else 0,new_max_span_mm=float(bb[bf].max())if bf.any()else 0,old_unbounded_mm2=float((~af).sum()*pix*pix),new_unbounded_mm2=float((~bf).sum()*pix*pix));rows.append(r)
 old,new=a,b
r=dict(scope='local actual before/after native crop; crop may censor long anchor outside ROI; no slicer or print proof',pixel=pix,directions=16,old_max=max(x['old_max_span_mm']for x in rows),new_max=max(x['new_max_span_mm']for x in rows),old_max_unbounded=max(x['old_unbounded_mm2']for x in rows),new_max_unbounded=max(x['new_unbounded_mm2']for x in rows),old_total_risk=sum(x['old_risk_mm2']for x in rows),new_total_risk=sum(x['new_risk_mm2']for x in rows),rows=rows)
print(json.dumps({k:v for k,v in r.items() if k!='rows'},indent=2),flush=True);(D/'local-directional-support.json').write_text(json.dumps(r,indent=2))
