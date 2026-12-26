"""Actual body raw roof spans with proposed support top contact envelope.
Gap is deliberate, not treated as prior-layer connected solid. Diagnostic only."""
from support_screen import *
from directional_support import rays
D=Path('narrow-merged/sacrificial-supports');T=load(Path('narrow-merged/row-mouth-full-successor/case-RAW-REVIEW.stl'))
pix=.2;xs=np.arange(-58.9,45,pix);ys=np.arange(-91.9,-33,pix);rows=[]
for name,z,roi in [('battery',10.10013,(-14,38,-70,-37)),('nrf',14.10013,(-51,-21,-89,-53))]:
    old=mask_at(T,z-.2,xs,ys);new=mask_at(T,z,xs,ys);support=load(D/('support-'+name+'.stl'))
    st=mask_at(support,z-.40013-.001,xs,ys) # physical upper support just below intentional .2 gap
    region=(xs[None,:]>=roi[0])&(xs[None,:]<=roi[1])&(ys[:,None]>=roi[2])&(ys[:,None]<=roi[3])
    risk=new&(distance_transform_edt(~old)*pix>.2+pix/2)&region;ix=np.argwhere(risk)
    # Two-sided directional shortest spans; support projected across intended
    # .2 gap only. A support top under the pixel itself gives 0 lateral span.
    a=rays(old,ix,pix,16);b=rays(old|st,ix,pix,16);b[st[ix[:,0],ix[:,1]]]=0.
    af=np.isfinite(a);bf=np.isfinite(b)
    r=dict(roof=name,layer_z_mm=z,gap_mm=.2,source_risk_pixels=len(ix),source_risk_area_mm2=float(len(ix)*pix*pix),source_max_shortest_span_mm=float(a[af].max()) if af.any() else None,source_p95_shortest_span_mm=float(np.quantile(a[af],.95)) if af.any() else None,source_unbounded_pixels=int((~af).sum()),with_support_projected_max_shortest_span_mm=float(b[bf].max()) if bf.any() else None,with_support_projected_p95_shortest_span_mm=float(np.quantile(b[bf],.95))if bf.any()else None,with_support_projected_unbounded_pixels=int((~bf).sum()))
    rows.append(r);print(r,flush=True)
(D/'support-span.json').write_text(json.dumps(dict(status='geometric contact projection above real support top, gap .2 deliberately not fused or prior connected layer; no slicer or physical filament proof',pixel=pix,directions=16,rows=rows),indent=2))
