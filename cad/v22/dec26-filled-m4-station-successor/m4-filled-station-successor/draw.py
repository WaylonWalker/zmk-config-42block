"""Native actual old/new station cross-section; graphics only."""
from pathlib import Path
import sys,json
import numpy as np,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Polygon,Circle,Rectangle
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'dec26-common-m4-station-dfm'))
from station import *
F=Path(sys.argv[1]);r=json.loads((F/'rank.json').read_text())[0]
def mesh(n):
 q=cq.importers.importStep(str(F/(n+'.step'))).val();v,t=q.tessellate(.025,.1);return np.asarray([[p.x,p.y,p.z]for p in v])[np.asarray(t)]
def section(tri):
 d=tri[:,:,1]-.00013;sel=(d.min(1)<0)&(d.max(1)>0);out=[]
 for t,dd in zip(tri[sel],d[sel]):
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
  if len(q)>3 and cur==a:ax.add_patch(Polygon(np.asarray(q),closed=True,fc=col,ec='none',alpha=.27))
 ax.add_collection(LineCollection(seg,colors=col,linewidths=1.3))
blue='#397ea9';orange='#cc873e';dark='#18364c';steel='#4c6374';brass='#d2a84c';green='#347c5a'
fig=plt.figure(figsize=(14,8.4),facecolor='#f4f7fa')
fig.text(.045,.95,'M4 plate boss fills the receiving taper',fontsize=24,fontweight='bold',color=dark,va='top')
fig.text(.045,.895,'Actual native Macro15 local section • preserve common M4×8, 2 mm plate, Ø7.5 / Ø4.5 flat bearing',fontsize=11,color='#52697a',va='top')
for i,(title,c,p) in enumerate([('SOURCE • previous local station','old-case','old-plate'),('CANDIDATE • filled root + upper taper','new-case','new-plate')]):
 ax=fig.add_axes([.055+i*.335,.19,.31,.63]);ax.set_title(title,loc='left',fontsize=13,fontweight='bold',color=dark);ax.set_aspect('equal');ax.set_xlim(-8,8);ax.set_ylim(-2.4,18.8);ax.set_xlabel('radius/X (mm)');ax.set_ylabel('Z (mm)');ax.grid(alpha=.1)
 add(ax,section(mesh(c)),blue);add(ax,section(mesh(p)),orange)
 ax.axhline(-2,color='#8695a1',lw=.8,ls=':');ax.axhline(0,color='#8695a1',lw=.7,ls=':')
 ax.add_patch(Rectangle((-3.61,-1.55),7.22,4,fc=steel,ec=dark,lw=.6,alpha=.9));ax.add_patch(Rectangle((-2,2.45),4,8,fc=steel,ec=dark,lw=.5,alpha=.9))
 for x0,x1 in [(-3.15,-2.03),(2.03,3.15)]:ax.add_patch(Rectangle((x0,6.45),x1-x0,4,fc=brass,ec='#946e28',lw=.5,alpha=.7))
 if i==0:
  ax.annotate('Original unfilled region',xy=(3.7,4.8),xytext=(-7.6,12.9),arrowprops=dict(arrowstyle='->',color=orange),fontsize=9,color=orange)
 else:
  ax.annotate('Filled taper\n.25 radial / .65 axial gap',xy=(3.8,5.15),xytext=(-7.8,12),arrowprops=dict(arrowstyle='->',color=orange),fontsize=9,color=orange)
  ax.annotate('45° root + R.15',xy=(5.55,.2),xytext=(1.15,-2.1),arrowprops=dict(arrowstyle='->',color=orange),fontsize=8,color=orange)
  ax.annotate(f'{r["extension"]:.1f} mm straight extra\n≥{r["wall"]:.1f} mm roof shell guard',xy=(0,r['pilot_end']-.3),xytext=(-7.6,17),arrowprops=dict(arrowstyle='->',color=green),fontsize=9,color=green)
  ax.plot([2.02,2.02],[10.45,12.45],color='#749185',lw=2,ls='--');ax.plot([2.02,2.02],[12.45,14.45],color='#a04436',lw=2,ls='--')
 ax.text(-7.5,18,'Same intended M4×8',fontsize=9,fontweight='bold',color=steel)
cx=fig.add_axes([.74,.48,.23,.31]);cx.set_title('UNCHANGED FLAT SEAT',fontsize=12,fontweight='bold',color=dark);cx.set_aspect('equal');cx.set_xlim(-4.3,4.3);cx.set_ylim(-4.3,4.3);cx.axis('off')
cx.add_patch(Circle((0,0),3.75,fc='#d8aa72',ec=orange,lw=1.4));cx.add_patch(Circle((0,0),2.25,fc='#f4f7fa',ec=dark,lw=1.0));cx.text(0,-.35,'Ø4.5',ha='center',fontsize=9,color=dark);cx.text(0,-3.25,'Ø7.5',ha='center',fontsize=9,color=dark)
tx=fig.add_axes([.735,.18,.25,.29]);tx.axis('off');tx.text(0,1,'Accidental screw length screen',fontsize=11,fontweight='bold',color=dark,va='top')
for j,v in enumerate(r['screw_lengths']):
 text=f'M4×{v["length"]}: {v["margin"]:+.2f} mm straight margin';note='zero CAD interference' if v['case_overlap']<1e-6 else 'COLLIDES with case roof'
 tx.text(0,.81-j*.23,text+'\n'+note,fontsize=9.5,color=green if v['case_overlap']<1e-6 else '#a04436',va='top')
fig.text(.055,.085,'Orange plate taper is real native material; deliberately relieved so it does not wedge, preserving flat cap preload and service clearance.',fontsize=10,color='#4c687b')
fig.text(.055,.05,'Candidate bounded source-local proof. Longer screws are NOT approved substitutions. Geometry alone cannot prevent insert pullout, plastic damage, or excessive torque.',fontsize=9,color='#607487')
fig.text(.055,.02,'Nominal insert Ø6.3×4 unconfirmed. Actual screw and instrumented physical print/pullout tests required before production adoption.',fontsize=9,color='#607487')
fig.savefig(F/'filled-native-station-section.png',dpi=155,bbox_inches='tight',pad_inches=.12)
