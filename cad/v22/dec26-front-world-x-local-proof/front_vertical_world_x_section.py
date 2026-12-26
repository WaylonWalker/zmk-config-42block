"""Source-derived display sections from native team-generated raw meshes, never original case reference.
Exact CAD fit gates held in native BRep reports; section drawing only, no source geometry edits."""
import numpy as np,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Circle,Rectangle,Polygon
from collections import defaultdict
from pathlib import Path
from seam_native import wire
import math
R=Path('../../');P=Path('front-vertical-world-x-wall-inmemory-proof');x,y,zseat=41.327271018279156,-14.0,5.5;cx,cy,yaw=45.79927155131911,-12.88500503838351,14.;c=math.cos(math.radians(yaw));s=math.sin(math.radians(yaw));normal=np.array([c,s,0.]);tangent=np.array([-s,c,0.]);up=np.array([0.,0.,1.]);origin=np.array([cx,cy,0.])
DT=np.dtype([('n','<f4',(3,)),('v','<f4',(3,3)),('a','<u2')])
def read(p):return np.fromfile(p,dtype=DT,offset=84)['v'].astype(float)
def section(tri,n,offset,e1,e2,origin=None):
    d=tri@n-offset;sel=(d.min(1)<0)&(d.max(1)>0);v=tri[sel];d=d[sel];ntri=len(v)
    if ntri==0:return np.empty((0,2,2))
    pts=np.full((ntri,3,3),np.nan)
    for j,(a,b) in enumerate([(0,1),(1,2),(2,0)]):
        m=(d[:,a]*d[:,b]<0);k=d[m,a]/(d[m,a]-d[m,b]);pts[m,j]=v[m,a]+(v[m,b]-v[m,a])*k[:,None]
    out=[]
    for q in pts:
        q=q[np.isfinite(q[:,0])]
        if len(q)==2:out.append(q)
    if not out:return np.empty((0,2,2))
    q=np.asarray(out);q=q-(np.zeros(3) if origin is None else origin);return np.stack([q@e1,q@e2],axis=-1)
def add(ax,seg,color,lw=1.1,alpha=1.,fill=None,hatch=None,ls='-'):
    if not len(seg):return
    if fill:
        # Display-only endpoint chaining; no CAD geometry is welded or altered.
        adj=defaultdict(list);edges=[]
        for q in seg:
            a,b=tuple(np.round(q[0],4)),tuple(np.round(q[1],4))
            if a==b:continue
            i=len(edges);edges.append((a,b));adj[a].append(i);adj[b].append(i)
        used=set()
        for i,(a,b) in enumerate(edges):
            if i in used:continue
            used.add(i);path=[a,b];cur=b
            while cur!=a:
                opts=[j for j in adj[cur] if j not in used]
                if not opts:break
                j=opts[0];used.add(j);u,v=edges[j];cur=v if u==cur else u;path.append(cur)
            if len(path)>3 and cur==a:
                z=np.asarray(path);area=abs(np.sum(z[:-1,0]*z[1:,1]-z[:-1,1]*z[1:,0]))/2
                if area>1e-4:ax.add_patch(Polygon(z,closed=True,facecolor=fill,edgecolor='none',alpha=.25,hatch=hatch))
    ax.add_collection(LineCollection(seg,colors=color,linewidths=lw,alpha=alpha,linestyles=ls))
# Actual local native BRep-generated triangulation sections after new ownership and hardware.
a=read(P/'center-RAW-REVIEW.stl');b=read(P/'side-RAW-REVIEW.stl');plate=np.concatenate([read(R/'hidden-plates/out/base-plate-0.stl'),read(R/'hidden-plates/out/base-plate-1.stl')]);screw=read(Path('common-m4-shcs/socket-head-illustrative-thread.stl'))+np.array([x,y,zseat])
import cadquery as cq
def native_mesh(path):
 q=cq.importers.importStep(str(path)).val();vv,tt=q.tessellate(.025,.1);return np.asarray([[v.x,v.y,v.z] for v in vv])[np.asarray(tt)]
groove=read(R/'porta-geometry/wiring-native/out/source-front-transverse-groove-tool.stl');routes=[native_mesh(R/'porta-geometry/wiring-native/out/right-thumb-all-stacked-miter-tool.step'),native_mesh(R/'center-thumb-u/out/thumb-native-center-tool.step')];loss=native_mesh(Path('front-vertical-world-x-source-guard-proof/native-clearance-only-source-loss.step'))
ex,ey,ez=np.eye(3)
blue='#367aa4';orange='#cf8a43';steel='#475968';gray='#8799a7';red='#b9544d';green='#477d61';dark='#1b3145'
fig=plt.figure(figsize=(14,9),facecolor='#f5f7fa')
fig.text(.045,.962,'Porta John • direct M4 stepped lap',fontsize=25,fontweight='bold',va='top',color=dark)
fig.text(.045,.915,'Actual local native CAD geometry after global-X ownership redesign • common M4×8 socket-head cap screw • review only',fontsize=11,color='#526678',va='top')
def axsetup(ax,xlim,ylim,title,xl,yl):
 ax.set_aspect('equal');ax.set_xlim(*xlim);ax.set_ylim(*ylim);ax.set_title(title,loc='left',fontweight='bold',fontsize=13,color=dark,pad=10);ax.set_xlabel(xl);ax.set_ylabel(yl);ax.grid(alpha=.12)
def part(ax,tri,n,off,e1,e2,col):
 add(ax,section(tri,n,off,e1,e2),col,1.,.95,col)
ax=fig.add_axes([.055,.49,.54,.33]);axsetup(ax,(29,58),(-3.4,24),'A  •  actual X–Z section through fastener','world X (mm)','Z (mm)')
for tri,col in [(a,blue),(b,orange),(plate,gray),(screw,steel)]:part(ax,tri,ey,y+.00017,ex,ez,col)
add(ax,section(loss,ey,y+.00017,ex,ez),green,1.2,.9,green)
ax.annotate('Side extracts along +X',xy=(56,19.5),xytext=(46.5,20.6),arrowprops=dict(arrowstyle='->',color=orange,lw=2),fontsize=9,color=orange,va='center')
ax.annotate('Integral side upper /\ninsert guard',xy=(x-3.8,11.8),xytext=(29.5,18),arrowprops=dict(arrowstyle='->',color=orange),fontsize=9,color=orange)
ax.annotate('Head accessed only from underside\nbase plate conceals it',xy=(x,3.25),xytext=(45.5,5.3),arrowprops=dict(arrowstyle='->',color=steel),fontsize=8.5,color=steel)
for sign in [-1,1]:
 lo=x+sign*2.1;hi=x+sign*3.15;ax.add_patch(Rectangle((min(lo,hi),9.5),abs(hi-lo),4,facecolor='#d4a64a',alpha=.62,edgecolor='#9e732b',lw=.55))
ax.text(31.5,14.9,'Ø6.3 × 4 heat-set insert\n(nominal envelope)',fontsize=8.3,color='#8d6a23')
ax.axhline(0,color=gray,lw=.8,ls=':')
bx=fig.add_axes([.63,.49,.32,.33]);axsetup(bx,(-22,-5),(0,23),'B  •  actual Y–Z through screw','world Y (mm)','Z (mm)')
for tri,col in [(a,blue),(b,orange),(screw,steel)]:part(bx,tri,ex,x+.00017,ey,ez,col)
for tri in routes:add(bx,section(tri,ex,x+.00017,ey,ez),red,1.3,.9,red)
bx.annotate('M4×8 shaft',xy=(y,8),xytext=(-21,15),arrowprops=dict(arrowstyle='->',color=steel),fontsize=8.5,color=steel)
cxax=fig.add_axes([.055,.13,.54,.25]);axsetup(cxax,(31,59),(-22,-5),'C  •  actual X–Y plan near low wiring at Z=2.8mm','world X (mm)','world Y (mm)')
for tri,col in [(a,blue),(b,orange)]:part(cxax,tri,ez,2.80017,ex,ey,col)
for tri in routes:add(cxax,section(tri,ez,2.80017,ex,ey),red,1.5,.9,red)
cxax.add_patch(Circle((x,y),3.5,fill=False,lw=1.1,edgecolor=steel,ls='--'));cxax.annotate('source thumb wiring',xy=(47,-9),xytext=(35,-7),arrowprops=dict(arrowstyle='->',color=red),fontsize=8.5,color=red)
tx=fig.add_axes([.64,.14,.31,.25]);tx.axis('off')
tx.text(0,1,'SOURCE GUARDS',fontsize=13,fontweight='bold',color=dark,va='top')
tx.text(0,.82,'• Original cap material lost: 0 mm³\n• Actual source thumb wall: 1.20 mm\n• Same common M4×8 head and screw\n• No separate splice connector\n• Whole assembled case not yet verified',fontsize=10,va='top',linespacing=1.6,color='#304d59')
fig.text(.05,.052,'Blue = center • Orange = side • Steel = same M4×8 • Gray = native plate • Red = authored thumb wiring • Green = native clearance-only source material.',fontsize=10,color='#526678')
fig.text(.05,.025,'Cross-sections for explanation only. Source guard proof exact native BRep; actual support-free slicing, physical fit and full-body replay pending.',fontsize=9,color='#607488')
fig.savefig(P/'actual-front-world-x-section.png',dpi=160,bbox_inches='tight',pad_inches=.12)
