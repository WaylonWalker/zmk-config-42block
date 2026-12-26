"""Actual native common cap recess proof from final positive BRep and seated native
screw envelope, exterior view and coaxial section. No render-added hole."""
import sys
from pathlib import Path
sys.path.insert(0,'../center-regular-u');from support_screen import mask_at
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np,cadquery as cq
from matplotlib.colors import to_rgba
from matplotlib.patches import Patch
O=Path('out');door=cq.importers.importStep(str(O/'door-standard-local.step')).val();screw=cq.importers.importStep(str(O/'door-standard-seated-screw-world.step')).val().translate((0,-25,-1)).rotate((0,0,0),(0,0,1),90)
def mesh(q):v,t=q.tessellate(.025,.08);return np.array([tuple(x)for x in v])[np.array(t)]
def paint(ax,m,ex,c,alpha=1):a=np.zeros(m.shape+(4,));a[m]=to_rgba(c,alpha);ax.imshow(a,extent=ex,origin='lower',interpolation='nearest')
fig,axs=plt.subplots(1,2,figsize=(12,6),facecolor='#f4f7fb',gridspec_kw={'width_ratios':[1,1]});a,b=axs;forbidden=None
for ax in axs:ax.set_aspect('equal');ax.axis('off');ax.set_facecolor('#f4f7fb')
x=np.arange(-20,20,.05);y=np.arange(-30,41,.05);e=[x[0]-.025,x[-1]+.025,y[0]-.025,y[-1]+.025];d=mesh(door);q=mesh(screw);paint(a,mask_at(d,-3.9993,x,y),e,'#3c5975');paint(a,mask_at(d,-3.5993,x,y)&~mask_at(d,-3.9993,x,y),e,'#88a9bf');paint(a,mask_at(q,-1.4493,x,y),e,'#d1a04e');a.set_xlim(-21,21);a.set_ylim(-30,41);a.set_title('Actual visible underside',fontweight='bold');a.annotate('Ø8.30 chamfered entrance',(3.8,32.5),(14,22),ha='center',fontsize=9,arrowprops={'arrowstyle':'->','color':'#59738b'});a.text(0,-19,'2 mm panel',ha='center',color='#eef4f9',fontweight='bold')
px=.025;x2=np.arange(23,42,px);y2=np.arange(-5,10,px);e2=[x2[0]-.0125,x2[-1]+.0125,y2[0]-.0125,y2[-1]+.0125];paint(b,mask_at(d[:,:,[1,2,0]],.0013,x2,y2),e2,'#3c5975');paint(b,mask_at(q[:,:,[1,2,0]],.0013,x2,y2),e2,'#d1a04e');b.set_xlim(23,44);b.set_ylim(-5.4,8.6);b.set_title('Actual coaxial section • M4×8 seated',fontweight='bold');b.annotate('',(28.35,-4.7),(36.65,-4.7),arrowprops={'arrowstyle':'<->','color':'#20394d','lw':1.3});b.text(32.5,-5.1,'Ø8.30 mouth',ha='center',fontsize=10);b.annotate('',(28.75,-3.0),(36.25,-3.0),arrowprops={'arrowstyle':'<->','color':'#20394d','lw':1.2});b.text(32.5,-2.9,'Ø7.50 cylindrical bore',ha='center',va='bottom',fontsize=9);b.annotate('',(39.1,-4),(39.1,-1.45),arrowprops={'arrowstyle':'<->','color':'#973f34','lw':1.5});b.text(39.5,-2.725,'2.55 mm\nhead inset',color='#973f34',fontsize=9,va='center');b.annotate('Flat bearing seat',(35,2.55),(39,6),ha='center',arrowprops={'arrowstyle':'->'},fontsize=9);b.annotate('0.4 × 45° entry',(28.35,-4),(25,-1.0),ha='center',arrowprops={'arrowstyle':'->'},fontsize=9)
fig.suptitle('PortaJohn flush battery door • shared original cap recess',fontsize=18,fontweight='bold',color='#20394d',y=.98);fig.text(.5,.92,'Native owner-approved Ø7.50 cylindrical bore  •  .40 × 45° entry chamfer  •  Ø7 × 4 socket cap, same M4×8',ha='center',fontsize=10,color='#486177');fig.legend(handles=[Patch(facecolor='#3c5975',label='Actual native door'),Patch(facecolor='#88a9bf',label='Actual entry chamfer'),Patch(facecolor='#d1a04e',label='Nominal seated M4 envelope')],loc='lower center',ncol=3,frameon=False,bbox_to_anchor=(.5,.045));fig.text(.5,.015,'Actual static and 13 door / 7 screw motion samples exact zero; nominal head radial clearance .25mm. Printed fit and driver socket unverified.',ha='center',fontsize=9,color='#973f34');fig.subplots_adjust(top=.86,bottom=.12,wspace=.18);fig.savefig(O/'standard-flush-door-native-recess.png',dpi=180)
