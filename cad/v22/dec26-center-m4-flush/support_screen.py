"""Layerwise rasterized support/bridge screen on actual binary STL.
Not toolpath simulation or physical proof. XY bridge axes only, samples are
0.10mm pixels at 0.20mm layer centers; overhang threshold 45 degrees.
"""
import argparse,json,struct,math
from pathlib import Path
import numpy as np
from scipy.ndimage import distance_transform_edt,label
def load(path):
    n=struct.unpack_from('<I',path.read_bytes(),80)[0]
    dt=np.dtype([('normal','<f4',(3,)),('pts','<f4',(3,3)),('attribute','<u2')])
    return np.fromfile(path,dtype=dt,offset=84,count=n)['pts'].astype(float)
def mask_at(t,z,xs,ys):
    cs=t[(t[:,:,2].min(1)<z)&(t[:,:,2].max(1)>z)]
    segs=[]
    # Each crossing triangle contributes one two-endpoint segment.
    for i,j in [(0,1),(1,2),(2,0)]:
        a=cs[:,i];b=cs[:,j]
        good=((a[:,2]<z)&(b[:,2]>z))|((b[:,2]<z)&(a[:,2]>z))
        k=np.nonzero(good)[0]
        p=a[good]+((z-a[good,2])/(b[good,2]-a[good,2]))[:,None]*(b[good]-a[good])
        segs.append((k,p[:,:2]))
    idx=np.concatenate([k for k,p in segs]);pts=np.concatenate([p for k,p in segs])
    order=np.argsort(idx)
    assert len(pts)==2*len(cs),'slice hit mesh vertex, adjust sample z'
    lines=pts[order].reshape(-1,2,2)
    a,b=lines[:,0],lines[:,1]
    arr=np.zeros((len(ys),len(xs)),bool)
    for j,y in enumerate(ys):
        sel=((a[:,1]<=y)&(b[:,1]>y))|((b[:,1]<=y)&(a[:,1]>y))
        x=a[sel,0]+(y-a[sel,1])/(b[sel,1]-a[sel,1])*(b[sel,0]-a[sel,0])
        # parity fill, robust to duplicate intersections
        arr[j]=np.searchsorted(np.sort(x),xs,side='right')%2==1
    return arr
def span_axes(prev,pix):
    # Only bounded void runs have material anchors at BOTH ends. Use actual
    # previous-layer occupied raster, not current-layer overhang pixels.
    def spans(m):
        out=np.full(m.shape,np.inf)
        for i,r in enumerate(m):
            # A bounded void run starts 1→0 and ends 0→1; only these
            # transitions can produce a two-sided span.
            changes=np.diff(r.astype(np.int8)); starts=np.flatnonzero(changes==-1)+1;ends=np.flatnonzero(changes==1)+1
            for a in starts:
                z=ends[np.searchsorted(ends,a)] if np.searchsorted(ends,a)<len(ends) else len(r)
                if z<len(r):out[i,a:z]=(z-a)*pix
            out[i,r]=0
        return out
    return np.minimum(spans(prev),spans(prev.T).T)
def main(path,out,pix=.1,layer=.2,roi=None):
    t=load(path);lo=t.min(axis=(0,1));hi=t.max(axis=(0,1))
    if roi is not None:lo[:2]=roi[0];hi[:2]=roi[1]
    xs=np.arange(lo[0]-1+pix/2,hi[0]+1,pix);ys=np.arange(lo[1]-1+pix/2,hi[1]+1,pix)
    zs=np.arange(layer/2+.00013,hi[2],layer)
    rows=[];prev=None
    # Screen support-required patches with no two-sided span in XY; small
    # raster fringe may be false-positive, so report actual area not guesses.
    for z in zs:
        m=mask_at(t,z,xs,ys)
        if prev is not None:
            dist=distance_transform_edt(~prev)*pix
            new=m&(dist>layer+pix/2) # 45° + half-pixel discretization guard
            if new.any():
                span=span_axes(prev,pix);bounded=new&np.isfinite(span);unbounded=new&~np.isfinite(span)
                labels,n=label(unbounded)
                max_island=np.bincount(labels.ravel())[1:].max()*pix*pix if n else 0
                rows.append({'z_mm':round(float(z),4),'overhang_area_mm2':round(new.sum()*pix*pix,3),'two_sided_bridge_area_mm2':round(bounded.sum()*pix*pix,3),'max_two_sided_bridge_span_mm':float(span[bounded].max()) if bounded.any() else 0,'unbounded_xy_area_mm2':round(unbounded.sum()*pix*pix,3),'largest_unbounded_xy_patch_mm2':round(max_island,3),'max_dist_to_previous_material_mm':float(dist[new].max())})
        prev=m
    report=dict(status='GEOMETRIC SCREEN ONLY – NO SLICER OR PHYSICAL PRINT',mesh=str(path),sampling={'layer_mm':layer,'pixel_mm':pix,'45deg_guard_mm':layer+pix/2},layers=len(zs),layers_with_steeper_overhang=len(rows),max_bounded_bridge_span_mm=max((r['max_two_sided_bridge_span_mm'] for r in rows),default=0),max_unbounded_patch_mm2=max((r['largest_unbounded_xy_patch_mm2'] for r in rows),default=0),layers_detail=rows,limitations=['Only X and Y straight bridge spans; no flow, material or actual slicer toolpaths','45 degree rule compares raster cross-sections, half-pixel tolerance; tiny false positives possible','Native battery and reset junctions geometrically experimental; preserve original support-free intent but physical validation pending'])
    out.write_text(json.dumps(report,indent=2))
    print(json.dumps({k:v for k,v in report.items() if k!='layers_detail'},indent=2))
    for r in rows:print(r)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('stl',type=Path);a.add_argument('out',type=Path);args=a.parse_args();main(args.stl,args.out)
