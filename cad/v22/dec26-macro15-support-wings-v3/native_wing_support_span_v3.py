from support_screen import *
from directional_support import rays
D=Path('narrow-merged/sacrificial-supports-v3');T=load(Path('narrow-merged/clean-ledge-successor/case-RAW-REVIEW.stl'))
S=load(D/'support-nrf-v3.stl');pix=.15;xs=np.arange(-60.925,58,pix);ys=np.arange(-92.925,58,pix);z=8.10013
prev=mask_at(T,z-.2,xs,ys);cur=mask_at(T,z,xs,ys);sup=mask_at(S,7.69913,xs,ys)
roi=(xs[None,:]>=-54.2)&(xs[None,:]<=-23.8)&(ys[:,None]>=-54.2)&(ys[:,None]<=-26.5)
risk=cur&(distance_transform_edt(~prev)*pix>.2+pix/2)&roi;ix=np.argwhere(risk);a=rays(prev,ix,pix,16);b=rays(prev|sup,ix,pix,16);b[sup[ix[:,0],ix[:,1]]]=0.
af=np.isfinite(a);bf=np.isfinite(b);r=dict(scope='actual cleaned full native body, projected support top across deliberate .20 gap; not physical or slicer',area_mm2=float(len(ix)*pix*pix),source_max=float(a[af].max()),source_p95=float(np.quantile(a[af],.95)),projected_max=float(b[bf].max()),projected_p95=float(np.quantile(b[bf],.95)),projected_unbounded_mm2=float((~bf).sum()*pix*pix))
print(r,flush=True);(D/'lower-wing-span-v3.json').write_text(json.dumps(r,indent=2))
