"""Additional directional bridge-anchor screen. Uses actual rasterized prior
layer, samples 16 XY orientations. Not a slicer, not a replacement for original
axis-only report. Reports shortest tested two-sided span at every risk pixel."""
from support_screen import *
import argparse
def rays(prev,idx,pix,nang=16):
 best=np.full(len(idx),np.inf);maxstep=max(prev.shape)*2
 for ang in np.linspace(0,np.pi,nang,endpoint=False):
  dy,dx=math.sin(ang),math.cos(ang);ds=[]
  for sign in [-1,1]:
   d=np.full(len(idx),np.inf);active=np.arange(len(idx))
   for step in range(1,maxstep+1):
    if not len(active):break
    q=idx[active]+np.array([round(step*dy*sign),round(step*dx*sign)])
    inside=(q[:,0]>=0)&(q[:,0]<prev.shape[0])&(q[:,1]>=0)&(q[:,1]<prev.shape[1])
    hit=np.zeros(len(active),bool);hit[inside]=prev[q[inside,0],q[inside,1]]
    d[active[hit]]=step*pix
    active=active[inside&~hit]
   ds.append(d)
  best=np.minimum(best,ds[0]+ds[1])
 return best
def main2(path,out,pix=.15,nang=16,only=None):
 t=load(path);lo=t.min((0,1));hi=t.max((0,1));xs=np.arange(lo[0]-1+pix/2,hi[0]+1,pix);ys=np.arange(lo[1]-1+pix/2,hi[1]+1,pix)
 allz=np.arange(.10013,hi[2],.2);rs=[]
 for z in allz:
  if z<.2 or (only is not None and all(abs(z-a)>.01 for a in only)):continue
  a=mask_at(t,z-.2,xs,ys);b=mask_at(t,z,xs,ys);dist=distance_transform_edt(~a)*pix
  risk=b&(~a)&(dist>.2+pix/2)
  idx=np.argwhere(risk)
  if not len(idx):continue
  best=rays(a,idx,pix,nang);f=np.isfinite(best);worst=float(best[f].max()) if f.any() else None
  r={'z_mm':float(z),'risk_pixels':len(idx),'worst_shortest_tested_span_mm':worst,'unbounded_directional_pixels':int((~f).sum()),'unbounded_area_mm2':float((~f).sum()*pix*pix),'max_nearest_previous_material_mm':float(dist[risk].max())}
  if f.any():
   q=idx[np.argmax(np.where(f,best,-1))];r['worst_span_xy_mm']=[float(xs[q[1]]),float(ys[q[0]])]
  rs.append(r);print(r,flush=True)
 report={'status':'additional actual directional bridge-anchor screen; geometric sampling only, not slicer','mesh':str(path),'pixel_mm':pix,'layer_mm':.2,'directions':nang,'selected_layers':only,'layers_with_risk':len(rs),'worst_shortest_tested_span_mm':max((r['worst_shortest_tested_span_mm'] or 0 for r in rs),default=0),'max_unbounded_area_mm2':max((r['unbounded_area_mm2'] for r in rs),default=0),'results':rs}
 out.write_text(json.dumps(report,indent=2))
 print({k:v for k,v in report.items() if k!='results'},flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('stl',type=Path);ap.add_argument('out',type=Path);ap.add_argument('--pixel',type=float,default=.15);ap.add_argument('--directions',type=int,default=16);ap.add_argument('--layer',type=float,action='append');a=ap.parse_args();main2(a.stl,a.out,a.pixel,a.directions,a.layer)
