"""Actual native STL section and 3D render; no image generation."""
import numpy as np,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Polygon,FancyArrowPatch
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.colors import to_rgb
from collections import defaultdict
from pathlib import Path
D=np.dtype([('n','<f4',(3,)),('v','<f4',(3,3)),('a','<u2')])
def read(p):return np.fromfile(p,dtype=D,offset=84)['v'].astype(float)
A,B=[read(Path('out')/('25-'+n+'.stl')) for n in ['center','side']]
def sec(tri,axis,val,axes):
 d=tri[:,:,axis]-val;sel=(d.min(1)<0)&(d.max(1)>0);v=tri[sel];d=d[sel];segs=[]
 for t,dist in zip(v,d):
  q=[]
  for i,j in [(0,1),(1,2),(2,0)]:
   if dist[i]*dist[j]<0:q.append(t[i]+dist[i]/(dist[i]-dist[j])*(t[j]-t[i]))
  if len(q)==2:segs.append(np.asarray(q)[:,axes])
 return np.asarray(segs)
def addsec(ax,seg,col):
 if not len(seg):return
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
  if len(path)>3 and cur==a:ax.add_patch(Polygon(np.asarray(path),closed=True,facecolor=col,edgecolor='none',alpha=.28))
 ax.add_collection(LineCollection(seg,colors=col,linewidths=1.35))
def draw(ax,tri,col):
 n=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);n/=np.maximum(np.linalg.norm(n,axis=1)[:,None],1e-20);shade=np.clip(.64+.36*(n@np.array([-.45,-.4,.8])),.5,1)
 face=np.clip(shade[:,None]*np.array(to_rgb(col))[None,:]+.055,0,1)
 ax.add_collection3d(Poly3DCollection(tri,facecolors=face,edgecolors='none',linewidths=0,zsort='average'))
blue='#347ca8';orange='#ce8b45';steel='#526575';brass='#d0a44c';dark='#17364d'
fig=plt.figure(figsize=(15,8.5),facecolor='#f4f7fa');fig.text(.045,.957,'M4 draw-in coupon v2 • 45° direct joint',fontsize=24,fontweight='bold',color=dark,va='top')
fig.text(.045,.904,'Actual 0.25 mm native geometry • same M4×8 socket head • redesigned for support-free original Z-up printing',fontsize=11,color='#52697a',va='top')
ax=fig.add_axes([.055,.19,.48,.64]);ax.set_aspect('equal');ax.set_xlim(-23,13);ax.set_ylim(-1,24);ax.set_title('A  •  true section through common screw',loc='left',fontsize=13,fontweight='bold',color=dark)
for tri,c in [(A,blue),(B,orange)]:addsec(ax,sec(tri,1,.00013,[0,2]),c)
s=np.array([-9.40685424949,5.8]);n=np.array([2**-.5,2**-.5]);u=np.array([2**-.5,-2**-.5])
def rect(t0,t1,r):
 return np.array([s+n*t0-u*r,s+n*t1-u*r,s+n*t1+u*r,s+n*t0+u*r])
for pts in [rect(-4,0,3.5),rect(0,8,2)]:ax.add_patch(Polygon(pts,closed=True,fc=steel,ec=dark,lw=.75))
# Illustrative nominal insert shell, outer 6.3mm, internal thread envelope4mm.
for k in [-1,1]:
 q=np.array([s+n*4+u*k*2.05,s+n*8+u*k*2.05,s+n*8+u*k*3.15,s+n*4+u*k*3.15]);ax.add_patch(Polygon(q,closed=True,fc=brass,ec='#9c742d',lw=.55))
ax.add_patch(FancyArrowPatch(tuple(s+n*8+np.array([3,2])),tuple(s+n*2+np.array([3,2])),arrowstyle='-|>',mutation_scale=18,color='#a14435',lw=2));ax.text(-.6,11.3,'Tightening draws\nLEFT + DOWN',fontsize=10,color='#a14435',fontweight='bold')
ax.annotate('45° sloping support face',xy=(-8.2,10.2),xytext=(-21,15),arrowprops=dict(arrowstyle='->',color=blue),fontsize=9,color=blue)
ax.annotate('Ruled upward pilot roof',xy=(-3.5,15.3),xytext=(-1,19.5),arrowprops=dict(arrowstyle='->',color=orange),fontsize=9,color=orange)
ax.annotate('Flat angled head bearing',xy=tuple(s),xytext=(-20,3),arrowprops=dict(arrowstyle='->',color=steel),fontsize=9,color=steel)
ax.axhline(0,color='#64798a',lw=.8,ls='--');ax.text(-22.4,-.65,'Z=0 print bed / head recessed 0.50 mm',fontsize=8,color='#64798a');ax.set_xlabel('X (mm)');ax.set_ylabel('Z (mm)');ax.grid(alpha=.1)
bx=fig.add_axes([.56,.51,.40,.33],projection='3d');bx.set_proj_type('ortho');bx.set_xlim(-23,23);bx.set_ylim(-10,10);bx.set_zlim(0,24);bx.set_box_aspect((46,20,24));bx.view_init(26,-65);bx.set_axis_off()
draw(bx,A,blue);draw(bx,B+np.array([9,0,0]),orange);bx.set_title('B  •  actual parts, separated',fontsize=13,fontweight='bold',color=dark,loc='left');bx.quiver(12,-9,12,-6,0,0,color=dark,lw=2,arrow_length_ratio=.17)
cx=fig.add_axes([.58,.19,.36,.25]);cx.set_aspect('equal');cx.set_xlim(-7,7);cx.set_ylim(-9.2,-6.7);cx.set_title('C  •  actual top gauge band',fontsize=13,fontweight='bold',color=dark,loc='left')
for tri,c in [(A,blue),(B,orange)]:addsec(cx,sec(tri,2,22.9,[0,1]),c)
cx.annotate('0.10 mm nominal exterior seam',xy=(0,-8.55),xytext=(-6.5,-7.05),arrowprops=dict(arrowstyle='->',color=dark),fontsize=8.5,color=dark);cx.text(-6.5,-8.6,'Measure top step across marks',fontsize=8,color=blue);cx.set_xlabel('X (mm)');cx.set_yticks([])
fig.text(.052,.102,'SUPPORT GEOMETRY SCREEN  •  old half-bridge 4.35 mm → new largest layer growth 0.97 mm  •  native raw meshes pass',fontsize=11,color='#28634d',fontweight='bold')
fig.text(.052,.067,'25° was superseded by the native 45° axis: equal horizontal/vertical draw components. Tested ±0.35 mm insert offsets with 0.30 mm initial gap; static CAD only.',fontsize=9,color='#52697a')
fig.text(.052,.035,'Print both parts in original Z-up orientation. Actual physical fit, bridge appearance, torque/strength and full Porta John integration remain unverified.',fontsize=9,color='#52697a')
fig.savefig('out/drawin-v2-actual-native-diagram.png',dpi=155,bbox_inches='tight',pad_inches=.10)
