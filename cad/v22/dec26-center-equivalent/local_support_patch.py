from support_screen import *
path=Path('out/center-native-equivalent-rim-RAW-REVIEW.stl');t=load(path);lo=t.min(axis=(0,1));hi=t.max(axis=(0,1));pix=.1;layer=.2;xs=np.arange(lo[0]-1+pix/2,hi[0]+1,pix);ys=np.arange(lo[1]-1+pix/2,hi[1]+1,pix);rows=[]
for z in [2.10013,2.30013,5.70013,5.90013,6.10013]:
 prev=mask_at(t,z-layer,xs,ys);m=mask_at(t,z,xs,ys);dist=distance_transform_edt(~prev)*pix;new=m&(dist>layer+pix/2);span=span_axes(prev,pix);ub=new&~np.isfinite(span);labels,n=label(ub)
 for i in range(1,n+1):
  y,x=np.where(labels==i);row=dict(z=z,count=len(x),area_mm2=len(x)*pix*pix,xy_bbox_mm=[float(xs[x.min()]),float(xs[x.max()]),float(ys[y.min()]),float(ys[y.max()])],max_dist_mm=float(dist[y,x].max()));rows.append(row);print(row,flush=True)
Path('out/final-support-patch-localization.json').write_text(json.dumps(rows,indent=2))
