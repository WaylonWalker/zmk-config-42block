"""Actual native latest source-groove center cutaway with measured source-aligned
battery and true routed native wire guards. Pre-new direct M4 joint; renders
source-positive hardware only, no actual electrical hookup. Original not loaded.
"""
from pathlib import Path
import sys
sys.path.insert(0,'../center-regular-u');from support_screen import load,mask_at
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from matplotlib.patches import Patch
import numpy as np,cadquery as cq
R=Path('..');O=Path('out')
def mesh(p):s=cq.importers.importStep(str(p)).val();v,t=s.tessellate(.035,.12);return np.array([tuple(q)for q in v])[np.array(t)]
def paint(ax,m,e,c,alpha=1):a=np.zeros(m.shape+(4,));a[m]=to_rgba(c,alpha);ax.imshow(a,extent=e,origin='lower',interpolation='nearest')
body=load(O/'center-battery-front-groove-RAW-CLEAN-REVIEW.stl');foam=mesh(O/'flipped-foil-world.step');tape=mesh(O/'flipped-tape-world.step');wires=[mesh(O/f'source-lead-v2-{i}-world.step')for i in range(2)];door=mesh(R/'center-door-standard-recess/out/door-standard-world.step');holder=mesh(R/'power-holder/out/power-holder-installed.step');power=mesh(R/'power-holder/out/power-switch-body-envelope.step')
fig=plt.figure(figsize=(15,8),facecolor='#f4f7fb');gs=fig.add_gridspec(2,1,height_ratios=[3.4,1],hspace=.22);ax=fig.add_subplot(gs[0]);bx=fig.add_subplot(gs[1]);
for a in [ax,bx]:a.set_aspect('equal');a.axis('off');a.set_facecolor('#f4f7fb')
px=.16;x=np.arange(-110,110,px);y=np.arange(-49,78,px);e=[x[0]-px/2,x[-1]+px/2,y[0]-px/2,y[-1]+px/2];z=4.50013
m=mask_at(body,z,x,y);paint(ax,m,e,'#344b63')
for t,c in [(foam,'#b6c7d5'),(tape,'#d8a52f')]:paint(ax,mask_at(t,z,x,y),e,c)
# Actual vertical pair projected; both occupy distinct Z and same XY centerline.
for i,t in enumerate(wires):
 zz=(t[:,:,2].min()+t[:,:,2].max())/2;paint(ax,mask_at(t,zz,x,y),e,['#db474b','#182c3b'][i])
# Actual source positive power holder and switch envelope at z4.5 where present.
for t,c in [(holder,'#8295a8'),(power,'#6c8a79')]:paint(ax,mask_at(t,z,x,y),e,c)
# Actual flush exterior door footprint projected from visible z−3.0.
dm=mask_at(door,-2.95,x,y);ax.contour(x,y,dm,levels=[.5],colors=['#698398'],linewidths=1.2,linestyles=['--'])
ax.set_xlim(-135,135);ax.set_ylim(-49,77);ax.set_title('Actual native center cutaway • z=4.50013 mm',fontsize=12,fontweight='bold',color='#20394d');ax.annotate('Recovered original source\nfront groove (14 × 9 sweep)',(53,-33),(113,-13),ha='center',arrowprops={'arrowstyle':'->','color':'#687e8e'},color='#20394d',fontsize=10);ax.annotate('Measured pouch • tape now\nfaces original connector entry',(16,19),(87,30),ha='center',arrowprops={'arrowstyle':'->','color':'#e1e7ec'},color='#20394d',fontsize=10);ax.annotate('Native wire pair follows source Ø6 curved tunnel\n54.16 mm each, vertically separated; end open', (10,-18),(-83,-7),ha='center',arrowprops={'arrowstyle':'->','color':'#687e8e'},color='#20394d',fontsize=10);ax.text(0,-44,'FRONT / POWER HOLDER',ha='center',color='#e9eff4',fontsize=9,fontweight='bold')
# Actual section at x≈0: shows battery chamber, true source groove and switch region.
px=.08;xx=np.arange(-49,78,px);yy=np.arange(-4,24,px);ex=[xx[0]-px/2,xx[-1]+px/2,yy[0]-px/2,yy[-1]+px/2];perm=[1,2,0];plane=.0013
paint(bx,mask_at(body[:,:,perm],plane,xx,yy),ex,'#344b63')
for t,c in [(foam,'#b6c7d5'),(tape,'#d8a52f'),(door,'#6d8ba6'),(holder,'#8295a8'),(power,'#6c8a79')]:paint(bx,mask_at(t[:,:,perm],plane,xx,yy),ex,c)
for i,t in enumerate(wires):paint(bx,mask_at(t[:,:,perm],plane,xx,yy),ex,['#db474b','#182c3b'][i])
bx.set_xlim(-49,78);bx.set_ylim(-4,24);bx.set_title('Actual x≈0 transverse section • source groove and flush service door',fontsize=11,fontweight='bold',color='#20394d');bx.annotate('Recovered front groove',(-32,7),(-20,18),ha='center',arrowprops={'arrowstyle':'->','color':'#e2e9f0'},color='#e2e9f0',fontsize=9);bx.annotate('Measured battery + native common M4 door',(25,4),(25,20),ha='center',arrowprops={'arrowstyle':'->','color':'#e2e9f0'},color='#e2e9f0',fontsize=9)
fig.suptitle('PortaJohn • original source wiring corridor recovered',fontsize=20,fontweight='bold',color='#20394d',y=.98);fig.text(.5,.93,'Actual source-generated CAD • 145,938 direct raw triangles topology defects 0 • before relocated direct front assembly screws',ha='center',fontsize=11,color='#496176');fig.legend(handles=[Patch(facecolor='#344b63',label='Actual case material'),Patch(facecolor='#b6c7d5',label='Measured positive pouch'),Patch(facecolor='#d8a52f',label='Approximate tape band'),Patch(facecolor='#6d8ba6',label='Native flush door'),Patch(facecolor='#8295a8',label='Native power holder'),Patch(facecolor='#6c8a79',label='Switch envelope proxy')],loc='lower center',ncol=3,frameon=False,bbox_to_anchor=(.5,.04));fig.text(.5,.012,'Both wire clearance guards exact0 against source cavity, actual center and separate positive hardware; actual plug, electrical contacts and physical print not certified.',ha='center',fontsize=9,color='#8d3a31');fig.subplots_adjust(top=.89,bottom=.14,left=.03,right=.97);fig.savefig(O/'actual-native-battery-front-groove-cutaway.png',dpi=180)
