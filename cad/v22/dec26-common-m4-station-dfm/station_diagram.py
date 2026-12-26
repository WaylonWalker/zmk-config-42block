"""Actual source-local Macro15 section plus analytical flat annulus print span."""
import numpy as np,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Polygon,Circle,FancyArrowPatch,Rectangle
from collections import defaultdict
from pathlib import Path
from station import *
def mesh(n):
 q=cq.importers.importStep(str(Path('out')/(n+'.step'))).val();v,t=q.tessellate(.025,.1);return np.asarray([[p.x,p.y,p.z]for p in v])[np.asarray(t)]
def section(tri):
 d=tri[:,:,1]-.00013;sel=(d.min(1)<0)&(d.max(1)>0);v=tri[sel];d=d[sel];out=[]
 for t,dd in zip(v,d):
  q=[]
  for i,j in ((0,1),(1,2),(2,0)):
   if dd[i]*dd[j]<0:q.append(t[i]+dd[i]/(dd[i]-dd[j])*(t[j]-t[i]))
  if len(q)==2:out.append(np.array(q)[:,[0,2]])
 return np.asarray(out)
def add(ax,seg,col):
 adj=defaultdict(list);edges=[]
 for s in seg:
  a,b=tuple(np.round(s[0],4)),tuple(np.round(s[1],4))
  if a==b:continue
  i=len(edges);edges.append((a,b));adj[a].append(i);adj[b].append(i)
 used=set()
 for i,(a,b) in enumerate(edges):
  if i in used:continue
  used.add(i);q=[a,b];cur=b
  while cur!=a:
   opts=[j for j in adj[cur] if j not in used]
   if not opts:break
   j=opts[0];used.add(j);u,v=edges[j];cur=v if u==cur else u;q.append(cur)
  if len(q)>3 and cur==a:ax.add_patch(Polygon(np.asarray(q),closed=True,fc=col,ec='none',alpha=.25))
 ax.add_collection(LineCollection(seg,colors=col,linewidths=1.25))
blue='#397ea9';orange='#cc873e';dark='#18364c';steel='#4c6374';brass='#d2a84c';green='#347c5a'
fig=plt.figure(figsize=(14,8),facecolor='#f4f7fa');fig.text(.045,.95,'2 mm M4 station • preserve the flat bearing seat',fontsize=24,fontweight='bold',color=dark,va='top');fig.text(.045,.895,'Actual source-generated Macro15 local station sections • existing Ø7.5 / Ø4.5 counterbore unchanged • isolated DFM review',fontsize=10.5,color='#52697a',va='top')
for i,(title,case,plate) in enumerate([('SOURCE • existing local station','actual-source-old-case','actual-source-old-plate'),('DFM • rooted boss + longer pilot','actual-source-new-local-case','actual-source-new-local-plate')]):
 ax=fig.add_axes([.055+i*.335,.19,.31,.63]);ax.set_title(title,loc='left',fontsize=13,fontweight='bold',color=dark);ax.set_aspect('equal');ax.set_xlim(-8,8);ax.set_ylim(-2.4,17);ax.set_xlabel('radius/X (mm)');ax.set_ylabel('Z (mm)');ax.grid(alpha=.1)
 add(ax,section(mesh(case)),blue);add(ax,section(mesh(plate)),orange)
 ax.axhline(-2,color='#8695a1',lw=.8,ls=':');ax.axhline(0,color='#8695a1',lw=.7,ls=':')
 ax.add_patch(Rectangle((-3.61,-1.55),7.22,4,fc=steel,ec=dark,lw=.6,alpha=.9));ax.add_patch(Rectangle((-2,2.45),4,8,fc=steel,ec=dark,lw=.5,alpha=.9))
 for x0,x1 in [(-3.15,-2.03),(2.03,3.15)]:ax.add_patch(Rectangle((x0,6.45),x1-x0,4,fc=brass,ec='#946e28',lw=.5,alpha=.7))
 if i==0:
  ax.annotate('.5 mm tip relief',xy=(0,10.7),xytext=(-7.6,12.5),arrowprops=dict(arrowstyle='->',color=blue),fontsize=9,color=blue)
  ax.annotate('Straight boss root',xy=(5.25,.1),xytext=(1.8,-2.1),arrowprops=dict(arrowstyle='->',color=orange),fontsize=8,color=orange)
 else:
  ax.annotate('1.4 mm straight relief',xy=(0,11.25),xytext=(-7.6,13.1),arrowprops=dict(arrowstyle='->',color=green),fontsize=9,color=green)
  ax.annotate('45° root blend + R.15',xy=(5.55,.2),xytext=(1.25,-2.1),arrowprops=dict(arrowstyle='->',color=orange),fontsize=8,color=orange)
 ax.text(-7.5,15.8,'Same M4×8',fontsize=9,fontweight='bold',color=steel)
cx=fig.add_axes([.74,.44,.23,.35]);cx.set_title('FLAT BEARING ANNULUS',fontsize=12,fontweight='bold',color=dark);cx.set_aspect('equal');cx.set_xlim(-4.3,4.3);cx.set_ylim(-4.3,4.3);cx.axis('off')
cx.add_patch(Circle((0,0),3.75,fc='#d8aa72',ec=orange,lw=1.4));cx.add_patch(Circle((0,0),2.25,fc='#f4f7fa',ec=dark,lw=1.0));cx.plot([-3,3],[2.25,2.25],lw=2.2,color='#a04436');cx.text(0,2.50,'6.0 mm tangent chord',fontsize=8.8,color='#a04436',ha='center')
cx.annotate('',xy=(2.25,0),xytext=(3.75,0),arrowprops=dict(arrowstyle='<->',color=dark,lw=1.2));cx.text(3,0.18,'1.5',fontsize=9,color=dark,ha='center')
cx.text(0,-.35,'Ø4.5',ha='center',fontsize=9,color=dark);cx.text(0,-3.25,'Ø7.5',ha='center',fontsize=9,color=dark)
tx=fig.add_axes([.73,.19,.25,.22]);tx.axis('off');tx.text(0,1,'Actual Z-up geometry screen',fontsize=11,fontweight='bold',color=dark,va='top');tx.text(0,.78,'Plate max growth 1.504 mm\nSame original flat annulus\nCase roof growth .212 mm\nNo extra broad shelf',fontsize=10,color='#36556a',va='top',linespacing=1.5)
fig.text(.055,.09,'Positive root blend and longer pilot are native source-local review only; flat head bearing remains exactly the owner-approved cylindrical geometry.',fontsize=10,color='#4c687b')
fig.text(.055,.055,'A slicer may use radial perimeter growth or a straight chord bridge. The 6 mm geometric chord is not a measured toolpath; inspect the actual case-profile slicer preview.',fontsize=9,color='#607487')
fig.text(.055,.023,'Nominal insert Ø6.3×4 unconfirmed; max head Ø7.22 / driver Ø3.464 checked geometrically. No full-body change, physical strength or print certification.',fontsize=9,color='#607487')
fig.savefig('out/actual-source-m4-station-dfm.png',dpi=155,bbox_inches='tight',pad_inches=.12)
