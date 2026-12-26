"""Actual original V3 and stronger 1.6 mm shell successor, native STL section."""
import numpy as np,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt,json
from matplotlib.collections import LineCollection
from matplotlib.patches import Polygon
from collections import defaultdict
from pathlib import Path
import sys
D=np.dtype([('n','<f4',(3,)),('v','<f4',(3,3)),('a','<u2')])
def read(p):return np.fromfile(p,dtype=D,offset=84)['v'].astype(float)
def section(tri,normal,val,e1,e2):
 d=tri@normal-val;sel=(d.min(1)<0)&(d.max(1)>0);out=[]
 for t,dist in zip(tri[sel],d[sel]):
  q=[]
  for i,j in [(0,1),(1,2),(2,0)]:
   if dist[i]*dist[j]<0:q.append(t[i]+dist[i]/(dist[i]-dist[j])*(t[j]-t[i]))
  if len(q)==2:
   q=np.asarray(q);out.append(np.stack([q@e1,q@e2],axis=-1))
 return np.asarray(out)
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
  if len(path)>3 and cur==a:ax.add_patch(Polygon(np.asarray(path),closed=True,facecolor=col,edgecolor='none',alpha=.27))
 ax.add_collection(LineCollection(seg,colors=col,linewidths=1.3))
root=Path(sys.argv[1]);A=read(root/'25-center.stl');B=read(root/'25-side.stl');C=read(Path('angled79/side-optional-relief.stl'))
r=json.loads(Path('angled/rank.json').read_text())[0]
psi=np.deg2rad(20);ex=np.array([np.cos(psi),np.sin(psi),0]);ez=np.array([0,0,1]);v=np.array([-np.sin(psi),np.cos(psi),0]);s=np.array([-7.5,-.95,5.8]);off=s@v
q=np.array([s@ex,s[2]]);nn=np.array([2**-.5,2**-.5]);uu=np.array([2**-.5,-2**-.5])
def rect(t0,t1,rr):return np.array([q+nn*t0-uu*rr,q+nn*t1-uu*rr,q+nn*t1+uu*rr,q+nn*t0+uu*rr])
blue='#347ca8';orange='#ce8b45';steel='#526575';brass='#d0a44c';dark='#17364d';green='#397f56'
fig=plt.figure(figsize=(14,7.7),facecolor='#f4f7fa')
fig.text(.055,.95,'V3 angled M4 cavity • add wrong-length clearance',fontsize=22,fontweight='bold',color=dark,va='top')
fig.text(.055,.895,'Actual native V3 section comparison • same existing 3–2–1 locators, angle, bearing and insert seat',fontsize=11,color='#52697a',va='top')
for i,(title,T,extra) in enumerate([('Original physical V3 comparison',B,1.4),('Isolated deeper-pilot candidate',C,r['tip_extra_mm'])]):
 ax=fig.add_axes([.055+i*.475,.25,.44,.58]);ax.set_aspect('equal');ax.set_xlim(-24,13);ax.set_ylim(-1,24);ax.set_title(title,loc='left',fontsize=13,fontweight='bold',color=dark)
 for tri,c in [(A,blue),(T,orange)]:addsec(ax,section(tri,v,off+.00013,ex,ez),c)
 for pts in [rect(-4,0,3.61),rect(0,8,2)]:ax.add_patch(Polygon(pts,closed=True,fc=steel,ec=dark,lw=.65))
 for k in [-1,1]:ax.add_patch(Polygon(np.array([q+nn*4+uu*k*2.05,q+nn*8+uu*k*2.05,q+nn*8+uu*k*3.15,q+nn*4+uu*k*3.15]),closed=True,fc=brass,ec='#9c742d',lw=.5))
 ax.annotate(f'{extra:.1f} mm straight extra',xy=q+nn*(8+extra*.7),xytext=(-4,19),arrowprops=dict(arrowstyle='->',color=green),fontsize=10,color=green)
 if i:
  for L,c in [(10,'#688a93'),(12,'#ae5c43')]:
   pts=rect(8,L,2);ax.plot(*pts[[0,1,2]].T,color=c,ls='--',lw=1.8);ax.annotate(f'×{L} tip',xy=q+nn*L,xytext=(5,8+L*.5),color=c,fontsize=9,arrowprops=dict(arrowstyle='->',color=c))
  ax.annotate('≥1.6 mm native expanded\nroof-shell guard',xy=q+nn*(8+extra)+[0,4.35],xytext=(-17,22),arrowprops=dict(arrowstyle='->',color=green),fontsize=9,color=green)
 ax.annotate('Same recessed M4×8',xy=q-nn*2,xytext=(-21,3),arrowprops=dict(arrowstyle='->',color=steel),fontsize=9,color=steel)
 ax.set_xlabel('screw-plane horizontal, mm');ax.set_ylabel('Z, mm');ax.grid(alpha=.1)
fig.text(.055,.17,'Preferred 1.6 mm shell: M4×8 / ×10 / ×12 straight spare 7.9 / 5.9 / 3.9 mm respectively in this generic coupon.',fontsize=12,fontweight='bold',color=green)
fig.text(.055,.11,'No native datum contact loss. 3 Z + 2 X + 1 Y, rank 6 and compressive ideal reaction fractions unchanged; no FDM preload or torque proof.',fontsize=10,color='#52697a')
fig.text(.055,.06,'Not a full Porta case. Do not replace the physical V2/V3 print until its trials finish. Longer screws are not approved; actual plastic, screw and insert need testing.',fontsize=10,color='#52697a')
fig.savefig('angled79/angled-relief-native-section.png',dpi=155,bbox_inches='tight',pad_inches=.12)
