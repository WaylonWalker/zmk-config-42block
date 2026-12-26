"""Actual native V3 STL sections and measured contact witness map."""
import numpy as np,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt,json
from matplotlib.collections import LineCollection
from matplotlib.patches import Polygon,FancyArrowPatch,Rectangle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.colors import to_rgb
from collections import defaultdict
from pathlib import Path
D=np.dtype([('n','<f4',(3,)),('v','<f4',(3,3)),('a','<u2')])
def read(p):return np.fromfile(p,dtype=D,offset=84)['v'].astype(float)
A,B=[read(Path('out')/('25-'+n+'.stl')) for n in ['center','side']];report=json.loads(Path('out/report.json').read_text())[0];contacts=report['datum']['rows'];r=report['datum']['reaction_fractions']
n=np.array(report['datum']['force_components']);psi=np.deg2rad(20);ex=np.array([np.cos(psi),np.sin(psi),0]);ez=np.array([0,0,1]);v=np.array([-np.sin(psi),np.cos(psi),0]);s=np.array([-7.5,-.95,5.8]);off=s@v
def section(tri,normal,val,e1,e2):
 d=tri@normal-val;sel=(d.min(1)<0)&(d.max(1)>0);v=tri[sel];d=d[sel];out=[]
 for t,dist in zip(v,d):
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
def draw(ax,tri,col,alpha=1):
 n=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);n/=np.maximum(np.linalg.norm(n,axis=1)[:,None],1e-20);shade=np.clip(.65+.35*(n@np.array([-.45,-.4,.8])),.52,1)
 face=np.clip(shade[:,None]*np.array(to_rgb(col))[None,:]+.05,0,1);ax.add_collection3d(Poly3DCollection(tri,facecolors=face,edgecolors='none',linewidths=0,alpha=alpha,zsort='average'))
blue='#347ca8';orange='#ce8b45';steel='#526575';brass='#d0a44c';dark='#17364d';colors={'X':'#b34d3c','Y':'#8e579f','Z':'#397f56'}
fig=plt.figure(figsize=(15,9),facecolor='#f4f7fa');fig.text(.045,.955,'M4 draw-in V3 • determinate printed datums',fontsize=24,fontweight='bold',color=dark,va='top');fig.text(.045,.906,'Actual native 0.25 prototype • 45° polar / 20° azimuth common M4×8 • all long ramps relieved',fontsize=11,color='#52697a',va='top')
ax=fig.add_axes([.055,.49,.47,.34]);ax.set_aspect('equal');ax.set_xlim(-24,13);ax.set_ylim(-1,24);ax.set_title('A  •  true screw-plane section',loc='left',fontsize=13,fontweight='bold',color=dark)
for tri,c in [(A,blue),(B,orange)]:addsec(ax,section(tri,v,off+.00013,ex,ez),c)
q=np.array([s@ex,s[2]]);nn=np.array([2**-.5,2**-.5]);uu=np.array([2**-.5,-2**-.5])
def rect(t0,t1,rr):return np.array([q+nn*t0-uu*rr,q+nn*t1-uu*rr,q+nn*t1+uu*rr,q+nn*t0+uu*rr])
for pts in [rect(-4,0,3.61),rect(0,8,2)]:ax.add_patch(Polygon(pts,closed=True,fc=steel,ec=dark,lw=.65))
for k in [-1,1]:ax.add_patch(Polygon(np.array([q+nn*4+uu*k*2.05,q+nn*8+uu*k*2.05,q+nn*8+uu*k*3.15,q+nn*4+uu*k*3.15]),closed=True,fc=brass,ec='#9c742d',lw=.5))
ax.annotate('1.4 mm straight tip relief',xy=q+nn*9.0,xytext=(-1,18),arrowprops=dict(arrowstyle='->',color=orange),fontsize=9,color=orange)
ax.annotate('Long ramps relieved',xy=(-8,12),xytext=(-21,18),arrowprops=dict(arrowstyle='->',color=blue),fontsize=9,color=blue)
ax.annotate('Same recessed M4×8',xy=q-nn*2,xytext=(-21,3),arrowprops=dict(arrowstyle='->',color=steel),fontsize=9,color=steel)
ax.set_xlabel('screw-plane horizontal (mm)');ax.set_ylabel('Z (mm)');ax.grid(alpha=.1)
bx=fig.add_axes([.555,.49,.40,.34],projection='3d');bx.set_proj_type('ortho');bx.set_xlim(-23,23);bx.set_ylim(-10,10);bx.set_zlim(0,24);bx.set_box_aspect((46,20,24));bx.view_init(22,-55);bx.set_axis_off();draw(bx,A,blue);draw(bx,B+np.array([10,0,0]),orange,.75)
for i,c in enumerate(contacts):
 x,y,z=c['center'];bx.scatter([x],[y],[z],c=colors[c['axis']],s=52,edgecolors='white',linewidths=.7,depthshade=False)
bx.set_title('B  •  actual separated print parts / datum points',loc='left',fontsize=13,fontweight='bold',color=dark)
cx=fig.add_axes([.055,.135,.46,.27]);cx.set_aspect('equal');cx.set_xlim(-10,2);cx.set_ylim(-9.5,9.5);cx.set_title('C  •  actual contact centroid plan',loc='left',fontsize=13,fontweight='bold',color=dark)
for i,c in enumerate(contacts):
 x,y,z=c['center'];col=colors[c['axis']];cx.scatter(x,y,s=90,c=col,edgecolors='white',zorder=4)
 cx.text(x+.35,y,c['axis']+str(sum(1 for j in range(i+1) if contacts[j]['axis']==c['axis']))+'  '+f"{c['area']:.2f}",fontsize=8.5,color=col,va='center')
cx.arrow(-3.5,0,-2.3,-.84,color=dark,width=.06,head_width=.45,length_includes_head=True);cx.text(-3.3,1.4,'X + Y draw',fontsize=9,color=dark);cx.set_xlabel('world X (mm)');cx.set_ylabel('world Y (mm)');cx.grid(alpha=.15)
tx=fig.add_axes([.55,.14,.40,.27]);tx.axis('off');tx.text(0,1,'ACTUAL 3–2–1 NATIVE CONTACT WITNESS',fontsize=13,fontweight='bold',color=dark,va='top')
tx.text(0,.82,'3 Z stops  •  1.26 / 1.26 / 0.70 mm²',fontsize=11,color=colors['Z'],fontweight='bold');tx.text(0,.67,'2 X stops  •  2.79 / 2.79 mm²',fontsize=11,color=colors['X'],fontweight='bold');tx.text(0,.52,'1 Y stop  •  2.43 mm²; opposite relieved',fontsize=11,color=colors['Y'],fontweight='bold')
tx.text(0,.33,'Ideal frictionless wrench rank 6; all contact loads compressive.\nActual FDM friction, contact stress/creep and torque not certified.',fontsize=10,color='#52697a',linespacing=1.4)
tx.text(0,.06,'Optional printed center tuning lands +0.10 X/Z; no extra hardware.',fontsize=9,color=dark)
fig.text(.05,.052,'Measure X gap, Z top step and Y front-face flush at the actual open witness marks. Manually register Y first, then gently tighten; do not force a jam.',fontsize=10,color='#52697a')
fig.text(.05,.023,'Generic calibration only. Native mesh geometry and ideal contact equilibrium verified; actual full keyboard service integration and physical print remain separate.',fontsize=9,color='#52697a')
fig.savefig('out/v3-determinate-native-datum-diagram.png',dpi=155,bbox_inches='tight',pad_inches=.10)
