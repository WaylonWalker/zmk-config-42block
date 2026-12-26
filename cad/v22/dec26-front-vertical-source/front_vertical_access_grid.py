from front_groove_station_grid import S,load
from screen_direct import seam_point
from scipy.ndimage import distance_transform_edt
import numpy as np,math,json
from pathlib import Path
a=np.load('front-groove-both-hands-grid-cache.npz');st,km,wm=a['stock'],a['key'],a['wire'];am=np.zeros_like(st)
for path in Path('../../porta-geometry/wiring-native/out').glob('sketch*-front-access-source-tool.step'):
 q=load(path);am|=S.vox(q);am|=S.vox(q.mirror('YZ'));print('source access',path.name,am.sum(),flush=True)
wm|=distance_transform_edt(~am,sampling=S.step)<=.8
# Conservative complete vertical envelope for route guard, actual smaller geometry still exact checked.
def cyl(x,y,z0,z1,r):
 u=np.arange(-r+.1,r,.4);xx,yy=np.meshgrid(u,u);sel=xx*xx+yy*yy<=r*r;pts=np.column_stack([xx[sel]+x,yy[sel]+y]);zz=np.arange(z0+.15,z1,.4);return np.column_stack([np.repeat(pts[:,0],len(zz)),np.repeat(pts[:,1],len(zz)),np.tile(zz,len(pts))])
rows=[]
for y in np.arange(-27.,5.,.5):
 try:sx,_,yaw=seam_point(float(y))
 except ValueError:continue
 for d in np.arange(3.5,6.1,.25):
  x=sx-d
  for seat in [5.5,5.8,6.0]:
   h=cyl(x,y,0,seat,3.75);sh=cyl(x,y,seat,seat+4,2.5);pi=cyl(x,y,seat+4,seat+8.4,2.8);g=cyl(x,y,seat+4,seat+8,4.15);b=cyl(x,y,seat,seat+.8,4.1);pt=np.concatenate([h,sh,pi,g,b]);whole=cyl(x,y,0,seat+8.4,4.15)
   # wm already includes .8mm Euclidean dilation. Whole head/guard radius conservative.
   geo=int(S.query(km,pt).sum()+(~S.query(st,pt)).sum());wire=int(S.query(wm,whole).sum())
   reach=d*math.cos(math.radians(yaw))+4.15
   if geo or wire:continue
   rows.append(dict(x=x,y=y,seat=seat,source_seam_x=sx,yaw=yaw,d=d,required_reach=reach,rail_z=seat+4,upper_return=23-(seat+8),score=0))
rows.sort(key=lambda d:(max(d['required_reach']-min(d['rail_z'],d['upper_return']),0),d['d'],abs(d['y']+19),abs(d['seat']-5.5)))
Path('front-vertical-access-grid.json').write_text(json.dumps(rows[:300],indent=2));print('COUNT',len(rows),'TOP',json.dumps(rows[:20]),flush=True)
