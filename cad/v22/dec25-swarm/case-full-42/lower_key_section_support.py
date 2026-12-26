"""Common-grid first-key layer growth / bridge audit from raw triangles.
Native and original source case incl only same local key region. Original
raw STL has known mesh defects; this is a geometric screen, NOT a slicer.
"""
import numpy as np,math,struct,json,zipfile,sys
from pathlib import Path
from scipy.ndimage import distance_transform_edt
from layout_exact import build
R=Path(__file__).parent;W=R.parents[2]
sys.path.insert(0,str(R.parent/'solid-macro'))
from support_screen import mask_at,span_axes
def triangles(data):
 n=struct.unpack_from('<I',data,80)[0];assert len(data)==84+50*n
 return np.frombuffer(data[84:],dtype=[('n','<f4',(3,)),('p','<f4',(3,3)),('a','<u2')])['p'].astype('f8')
def local(t,k):
 t=t.copy();t[:,:,0]-=k['x'];t[:,:,1]-=k['y']
 a=math.radians(-k['rotation']);c,s=math.cos(a),math.sin(a);x=t[:,:,0].copy();y=t[:,:,1].copy();t[:,:,0]=x*c-y*s;t[:,:,1]=x*s+y*c
 return t
def audit(t,k,step=.1,layer=.2):
 t=local(t,k)
 xs=np.arange(-15+step/2,15,step);ys=np.arange(-18+step/2,16,step)
 yy,xx=np.meshgrid(ys,xs,indexing='ij');scope=(np.abs(xx)<=11)&(yy>=-17.5)&(yy<=12)
 # Filter triangles outside Y raster range; parity fill includes all X intersections.
 t=t[(t[:,:,1].min(1)<ys.max())&(t[:,:,1].max(1)>ys.min())]
 prev=None;rows=[]
 for z in np.arange(.10013,8,layer):
  m=mask_at(t,z,xs,ys)
  if prev is not None:
   d=distance_transform_edt(~prev)*step;new=m&(d>layer+step/2)&scope
   if new.any():
    spans=span_axes(prev,step);bound=new&np.isfinite(spans);unbound=new&~np.isfinite(spans)
    rows.append(dict(z_mm=float(z),risk_area_mm2=float(new.sum()*step**2),max_growth_mm=float(d[new].max()),bounded_bridge_area_mm2=float(bound.sum()*step**2),unbounded_area_mm2=float(unbound.sum()*step**2),max_xy_bridge_span_mm=float(spans[bound].max()) if bound.any() else 0))
  prev=m
 rows.sort(key=lambda x:x['risk_area_mm2'],reverse=True)
 return dict(worst_layers=rows[:10],max_growth_mm=max((r['max_growth_mm'] for r in rows),default=0),xy_mm=step,layer_mm=layer,scope='local key XY x±11,y−17.5..12, z0..8; raster x±15,y−18..16; previous-layer support only, x/y bridge axes')
if __name__=="__main__":
 archive=zipfile.ZipFile(__import__('os').environ['PORTA_REFERENCE_ARCHIVE'])
 ref=triangles(archive.read('porta-john-v21/current/inputs/original-right.stl'));can=triangles((R/'lower-v9a-proof/right-after-1-valid.stl').read_bytes());k=build()[0]
 result={}
 for name,t in [('original_reference',ref),('native_first_key',can)]:
  result[name]=audit(t,k);print(name,result[name],flush=True)
 (R/'lower-v9a-proof/first-key-section-support-comparison.json').write_text(json.dumps(dict(method='common-grid parity cross-sections, source original includes adjacent lower/wiring details omitted in first-key proof; bridge axes X/Y only; screen not print',results=result),indent=2))
