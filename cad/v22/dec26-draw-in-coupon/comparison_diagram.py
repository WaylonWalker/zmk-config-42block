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

import zipfile
z=zipfile.ZipFile('../porta-john-tapered-m4-fit-calibration.zip')
oldA=np.frombuffer(z.read('25-center.stl'),dtype=D,offset=84)['v'].astype(float)+[-14,-12,0]
oldB=np.frombuffer(z.read('25-side.stl'),dtype=D,offset=84)['v'].astype(float)+[-9,-12,0]
fig=plt.figure(figsize=(14,7.5),facecolor='#f4f7fa');fig.text(.045,.945,'From shelf bridge to 45° draw-in',fontsize=25,fontweight='bold',color=dark,va='top');fig.text(.045,.89,'Actual native mesh sections from the old printed 0.25 mm pair and the new 0.25 mm prototype',fontsize=11,color='#52697a',va='top')
def setup(ax,title,xlim):
 ax.set_title(title,loc='left',fontsize=14,fontweight='bold',color=dark);ax.set_aspect('equal');ax.set_xlim(*xlim);ax.set_ylim(-.5,23.7);ax.set_xlabel('X (mm)');ax.set_ylabel('Z (mm)');ax.grid(alpha=.1)
a=fig.add_axes([.055,.24,.40,.58]);setup(a,'OLD • horizontal overlap shelf',(-15,15))
for tri,c in [(oldA,blue),(oldB,orange)]:addsec(a,sec(tri,1,.00013,[0,2]),c)
a.plot([-9,.05],[9.5,9.5],color='#af493b',lw=3,ls='--');a.annotate('Horizontal roof bridges\n8.7 mm across Y (out of page)',xy=(-7,9.5),xytext=(-14,15.8),arrowprops=dict(arrowstyle='->',color='#af493b'),fontsize=10,color='#af493b',fontweight='bold')
a.annotate('Vertical M4 only clamps Z',xy=(-4.75,7),xytext=(1,2),arrowprops=dict(arrowstyle='->',color=steel),fontsize=9,color=steel)
b=fig.add_axes([.52,.24,.43,.58]);setup(b,'NEW • continuous 45° sloping support',(-23,13))
for tri,c in [(A,blue),(B,orange)]:addsec(b,sec(tri,1,.00013,[0,2]),c)
b.plot([.05,-9.95],[2,12],color='#367e62',lw=3,ls='--');b.annotate('No broad horizontal shelf',xy=(-7,9.05),xytext=(-20,14),arrowprops=dict(arrowstyle='->',color='#367e62'),fontsize=10,color='#367e62',fontweight='bold')
b.annotate('45° screw draws seam closed',xy=(-8,7.2),xytext=(-21,2.1),arrowprops=dict(arrowstyle='->',color=steel),fontsize=9,color=steel)
fig.text(.055,.15,'OLD SIDE  •  max layer growth 4.355 mm  •  downward horizontal area 55.43 mm²',fontsize=10,color='#af493b',fontweight='bold')
fig.text(.055,.115,'NEW SIDE  •  max layer growth 0.971 mm  •  downward horizontal area 0.00785 mm²',fontsize=10,color='#367e62',fontweight='bold')
fig.text(.055,.06,'Actual native mesh sections, same original Z-up print orientation. 0.2mm geometry-only layer screen; not a slicer or physical strength certification.',fontsize=9,color='#52697a')
fig.savefig('out/old-v-new-native-section-comparison.png',dpi=150,bbox_inches='tight',pad_inches=.10)
