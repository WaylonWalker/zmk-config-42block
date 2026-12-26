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
R=Path('../../');P=Path('front-vertical-trimmed-transfer-proof');x,y,zseat=42.449247031073476,-18.5,5.5;cx,cy,yaw=46.92124756411343,-17.38500503838351,14.;c=math.cos(math.radians(yaw));s=math.sin(math.radians(yaw));normal=np.array([c,s,0.]);tangent=np.array([-s,c,0.]);up=np.array([0.,0.,1.]);origin=np.array([cx,cy,0.])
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
center=read(R/'battery-source-corridor/out/center-source-front-access-RAW-CLEAN-REVIEW.stl');side=read(R/'porta-geometry/wiring-native/out/right-source-front-before-fresh-thumb.stl');groove=read(R/'porta-geometry/wiring-native/out/source-front-transverse-groove-tool.stl');tongue=read(P/'trimmed-side-tongue-review.stl');screw=read(Path('common-m4-shcs/socket-head-illustrative-thread.stl'))+np.array([x,y,zseat]);plate=np.concatenate([read(R/'hidden-plates/out/base-plate-0.stl'),read(R/'hidden-plates/out/base-plate-1.stl')]);srcstock=read(R/'porta-geometry/deliver/native-outer-stock.stl')
fig=plt.figure(figsize=(15,9),facecolor='#f5f7fa');fig.text(.045,.965,'Porta John • relocated front M4 station',fontsize=24,fontweight='bold',color='#162c42',va='top');fig.text(.045,.915,'Actual source-derived sections • recovered asymmetric original wiring groove preserved • complete direct-joint case integration pending',fontsize=11,color='#526678',va='top')
blue='#377ba8';orange='#cc842e';groove_c='#d95041';tongue_c='#5b9c5d';dark='#263a4e';gray='#8698aa';steel='#46596c'
# A: actual XY source section at screw bearing seat. native groove overlay includes mirrored left in positive frame.
ax=fig.add_axes([.055,.13,.38,.70]);ax.set_aspect('equal');ax.set_xlim(25,78);ax.set_ylim(-55,-4);ax.set_title('A  •  native plan slice at Z = 5.5 mm',loc='left',fontsize=13,fontweight='bold',color=dark,pad=12)
ex=np.array([1.,0,0]);ey=np.array([0.,1,0]);ez=np.array([0.,0,1.])
for tri,col in [(center,blue),(side,orange)]:add(ax,section(tri,ez,5.50013,ex,ey),col,.75,.8)
add(ax,section(groove,ez,5.50013,ex,ey),groove_c,1.3,.9,groove_c)
ml=groove.copy();ml[:,:,0]*=-1;add(ax,section(ml,ez,5.50013,ex,ey),groove_c,1.1,.65,None,None,'--')
_,edges,_=wire();pts=np.array([[p.x,p.y] for e in edges for p in [e.positionAt(i/60) for i in range(61)]]);ax.plot(pts[:,0],pts[:,1],color='#173e58',lw=1.6,ls=':')
ax.add_patch(Circle((x,y),3.5,facecolor=steel,edgecolor=dark,lw=.7,alpha=.75));ax.add_patch(Circle((x,y),4.95,fill=False,edgecolor=tongue_c,lw=1.4,ls='--'));ax.plot(x,y,'+',color='white',ms=8,mew=1.6)
ax.annotate('Selected vertical M4 axis\nX 42.449  /  Y −18.5',xy=(x,y),xytext=(28,-8),arrowprops=dict(arrowstyle='->',color=dark),fontsize=9,color=dark)
ax.annotate('Original source groove\nright solid / reflected left dashed',xy=(50,-38),xytext=(26,-51),arrowprops=dict(arrowstyle='->',color=groove_c),fontsize=9,color=groove_c)
ax.text(27,-23,'green = +0.8 mm route guard',fontsize=8,color=tongue_c);ax.grid(alpha=.12);ax.set_xlabel('world X (mm)');ax.set_ylabel('world Y (mm)')
# B: actual source cross-sectional view along Y at screw x, with actual native tube guide.
bx=fig.add_axes([.48,.53,.47,.27]);bx.set_aspect('equal');bx.set_xlim(-47,-8);bx.set_ylim(-4,25);bx.set_title('B  •  true Y–Z slice through screw axis',loc='left',fontsize=13,fontweight='bold',color=dark,pad=10)
for tri,col in [(center,blue),(side,orange)]:add(bx,section(tri,ex,x+.00017,ey,ez),col,.9,.9)
add(bx,section(groove,ex,x+.00017,ey,ez),groove_c,1.4,.9,groove_c)
add(bx,section(plate,ex,x+.00017,ey,ez),gray,.9,.9,gray)
add(bx,section(tongue,ex,x+.00017,ey,ez),tongue_c,1.4,.95,tongue_c)
add(bx,section(screw,ex,x+.00017,ey,ez),steel,1.1,1,steel)
bx.add_patch(Rectangle((y-4.95,-.8),9.9,15.7,fill=False,edgecolor=tongue_c,ls='--',lw=1.2))
bx.annotate('Source wiring cavity',xy=(-39,7),xytext=(-44,19),arrowprops=dict(arrowstyle='->',color=groove_c),fontsize=9,color=groove_c)
bx.annotate('Actual trimmed tongue\n& native cap screw',xy=(y,13),xytext=(-28,23),arrowprops=dict(arrowstyle='->',color=tongue_c),fontsize=9,color=tongue_c)
bx.set_ylabel('Z (mm)');bx.set_xlabel('world Y (mm)');bx.grid(alpha=.13)
# C: source normal section, actual native slice before new center ownership; actual trimmed tongue highlighted.
cxax=fig.add_axes([.48,.13,.47,.30]);cxax.set_aspect('equal');cxax.set_xlim(-14,10);cxax.set_ylim(-3.2,24);cxax.set_title('C  •  actual local seam-normal section',loc='left',fontsize=13,fontweight='bold',color=dark,pad=10)
plane=float(origin@tangent)+.00013
for tri,col in [(center,blue),(side,orange)]:add(cxax,section(tri,tangent,plane,normal,up,origin),col,.8,.78)
add(cxax,section(tongue,tangent,plane,normal,up,origin),tongue_c,1.5,.95,tongue_c)
add(cxax,section(screw,tangent,plane,normal,up,origin),steel,1.2,1,steel)
add(cxax,section(plate,tangent,plane,normal,up,origin),gray,.8,.8,gray)
xlocal=float((np.array([x,y,0])-origin)@normal)
cxax.annotate('insert guard 1 mm',xy=(xlocal-4.15,11.2),xytext=(-13,16.5),arrowprops=dict(arrowstyle='->',color=tongue_c),fontsize=8.5,color=tongue_c)
cxax.annotate('hidden M4×8 head\nplate removed to service',xy=(xlocal,3.3),xytext=(1,5),arrowprops=dict(arrowstyle='->',color=steel),fontsize=8.5,color=steel)
cxax.axvline(0,color=dark,ls=':',lw=.9);cxax.set_xlabel('local seam-normal X (mm)');cxax.set_ylabel('Z (mm)');cxax.grid(alpha=.12)
fig.text(.055,.055,'Exact local BRep gates: original route/access +0.8 mm guard = 0 • key overlap = 0 • stock outside = 0 • native plate coverage = 100% • rail contact ≈ 99.74% each • full case ownership + print still pending.',fontsize=10,color='#235b48')
fig.text(.055,.025,'Blue / orange = current source case sections before new joint; green = actual source-clipped native side tongue, not a complete assembled case. Sections for visual explanation only; CAD proof reports govern.',fontsize=9,color='#607488')
fig.savefig(P/'actual-source-front-vertical-section.png',dpi=150,bbox_inches='tight',pad_inches=.10)
