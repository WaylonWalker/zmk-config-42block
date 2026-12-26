"""Per-raw-connected-component geometric projected stroke audit.
No geometry changes. Distinguishes close letters touching in a 2D raster
from actual individual glyphs losing connectivity at nozzle-scale opening.
Retains original whole-color raster screen as a separate recorded metric.
"""
import argparse, json, math
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.ndimage import label,binary_opening,distance_transform_edt,maximum_filter
DT=np.dtype([('n','<f4',(3,)),('p','<f4',(3,3)),('attr','<u2')])
def audit(path,pixel=.02):
 a=np.fromfile(path,dtype=DT,offset=84)['p']
 _,inv=np.unique(a.reshape(-1,3),axis=0,return_inverse=True);faces=inv.reshape(-1,3)
 edges=np.concatenate([faces[:,[0,1]],faces[:,[1,2]],faces[:,[2,0]]])
 g=coo_matrix((np.ones(len(edges)),(edges[:,0],edges[:,1])),shape=(int(inv.max())+1,int(inv.max())+1))
 n,comp=connected_components(g,directed=False)
 rec=[]
 for i in range(n):
  tri=a[comp[faces[:,0]]==i][:,:,:2]
  lo=tri.reshape(-1,2).min(0)-.3;hi=tri.reshape(-1,2).max(0)+.3
  w,h=np.ceil((hi-lo)/pixel).astype(int)+1;im=Image.new('1',(int(w),int(h)),0);d=ImageDraw.Draw(im)
  for t in tri:d.polygon([tuple(p) for p in (t-lo)/pixel],fill=1)
  q=np.array(im.convert('L'))>0;before=int(label(q)[1])
  test=[]
  for nozzle in (.4,.2):
   r=nozzle/2;N=int(math.ceil(r/pixel));y,x=np.ogrid[-N:N+1,-N:N+1];disk=(x*x+y*y)*pixel*pixel<=r*r+1e-12
   opened=binary_opening(q,structure=disk);after=int(label(opened)[1]);test.append(dict(nozzle_mm=nozzle,before_components=before,after_components=after,retained_percent=float(100*opened.sum()/q.sum()),nonempty=bool(opened.any()),component_preserved=before==after and after>0))
  rec.append(dict(raw_component=i,triangles=len(tri),bounds_xy=[*[float(x) for x in tri.reshape(-1,2).min(0)],*[float(x) for x in tri.reshape(-1,2).max(0)]],screens=test))
 return dict(file=path.name,pixel_mm=pixel,actual_raw_components=n,components=rec,limits='Individual native glyph projection screen, not a slicer or print certification. Whole-color raster screen remains unchanged.',pass_each={str(z):all(q['component_preserved'] for r in rec for q in r['screens'] if q['nozzle_mm']==z) for z in (.4,.2)})
def main():
 a=argparse.ArgumentParser();a.add_argument('paths',nargs='+',type=Path);a.add_argument('--out',type=Path,required=True);a=a.parse_args();r=[audit(p) for p in a.paths];a.out.write_text(json.dumps(r,indent=2));print(json.dumps([{k:v for k,v in x.items() if k!='components'} for x in r],indent=2))
if __name__=='__main__':main()
