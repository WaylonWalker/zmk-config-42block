"""Generate orthographic views from the exported STEP, not conceptual art."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from pathlib import Path
import cadquery as cq
def shape(path):
    return cq.importers.importStep(str(path)).val()
def mesh(s):
    v,t=s.tessellate(.12,.18)
    return np.asarray([x.toTuple() for x in v])[np.asarray(t)]
def draw(ax, objects, view, title, subtitle):
    d=np.asarray(view,dtype=float);d/=np.linalg.norm(d)
    u=np.cross(np.array([0,0,1.]),d);u/=np.linalg.norm(u)
    v=np.cross(d,u)
    tris=[];rgb=[]
    light=(d+.8*v+.5*u);light/=np.linalg.norm(light)
    for t,color in objects:
        n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])
        nz=np.linalg.norm(n,axis=1)
        nonzero=nz>1e-10
        t=t[nonzero];n=n[nonzero]/nz[nonzero,None]
        # Back-face culling for closed solids.
        vis=n@d>0;t=t[vis];n=n[vis]
        shade=.35+.65*np.clip(n@light,0,1)
        tris.append(t);rgb.append(np.asarray(color)[None,:]*shade[:,None])
    t=np.concatenate(tris);c=np.concatenate(rgb)
    pts=np.stack([t@u,t@v],axis=-1); zs=t@d
    lo=pts.min(axis=(0,1)); hi=pts.max(axis=(0,1))
    span=hi-lo; scale=1200/max(span); pad=24
    verts=(pts-lo)*scale+pad
    w,h=np.ceil(span*scale).astype(int)+2*pad+1
    buf=np.full((h,w),-np.inf); im=np.zeros((h,w,4),dtype=float)
    for tri,z,col in zip(verts,zs,c):
        a,b,e=tri
        x0,y0=np.floor(tri.min(axis=0)).astype(int)
        x1,y1=np.ceil(tri.max(axis=0)).astype(int)
        xs,ys=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5)
        denom=(b[1]-e[1])*(a[0]-e[0])+(e[0]-b[0])*(a[1]-e[1])
        if abs(denom)<1e-9: continue
        q=((b[1]-e[1])*(xs-e[0])+(e[0]-b[0])*(ys-e[1]))/denom
        r=((e[1]-a[1])*(xs-e[0])+(a[0]-e[0])*(ys-e[1]))/denom
        s=1-q-r; depth=q*z[0]+r*z[1]+s*z[2]
        patch=buf[y0:y1+1,x0:x1+1]
        m=(q>=-1e-7)&(r>=-1e-7)&(s>=-1e-7)&(depth>patch)
        patch[m]=depth[m]
        im[y0:y1+1,x0:x1+1][m]=[*col,1]
    ax.imshow(im,origin='lower',interpolation='hanning');ax.set_aspect('equal');ax.axis('off')
    ax.set_title(title,fontsize=15,loc='left',fontweight='bold',color='#14213d',pad=12)
    ax.text(.01,-.05,subtitle,fontsize=10,ha='left',va='top',transform=ax.transAxes,color='#475569')


center=shape(Path('out-latch/center-stage.step')); case=mesh(center)
half=mesh(center.intersect(cq.Solid.makeBox(300,150,30,cq.Vector(-150,-75,-.1))).clean())
door=mesh(shape(Path('door-variant-v2/door.step')))
screw=mesh(shape(Path('door-variant-v2/screw-envelope.step'))+cq.Vector(0,0,-7)) if False else mesh(shape(Path('door-variant-v2/screw-envelope.step')))+np.array([0,0,-8])
fig,axs=plt.subplots(1,3,figsize=(15,6.1),facecolor='#f5f7fb')
for a in axs:a.set_facecolor('#f5f7fb')
blue=[.32,.61,.87];teal=[.2,.67,.52]
draw(axs[0],[(case,blue)],(1,-1,-1.6),'01  Actual center underside','Battery, reset and front original insert cavities')
# Exact native center slice through mid-height in Z to reveal cavites
slice_shape=center.intersect(cq.Solid.makeBox(300,150,6,cq.Vector(-150,-75,-.1))).clean()
draw(axs[1],[(mesh(slice_shape),blue)],(1,-1,2),'02  Cutaway at z≈6 mm','Solid stock, actual battery pocket / retention')
draw(axs[2],[(door,teal),(screw,[.62,.65,.70])],(1,-1,-1.5),'03  New SHCS door','M4×8 cap head, 0.45 mm recess • exploded')
fig.suptitle('PORTA JOHN • NATIVE CENTER BATTERY + M4 DOOR',x=.055,y=.94,ha='left',fontsize=21,fontweight='bold',color='#0f172a')
fig.text(.055,.88,'Actual CAD • battery 0.106% unsigned material discrepancy • center raw mesh blocked • deliberate M4 door redesign',fontsize=10,color='#475569')
fig.subplots_adjust(left=.035,right=.965,bottom=.18,top=.78,wspace=.05)
fig.savefig('center-battery-preview.png',dpi=160,bbox_inches='tight',facecolor=fig.get_facecolor())
