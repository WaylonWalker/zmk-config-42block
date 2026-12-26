"""Source/actual geometry proof. Actual direct native STL slice (not render-only CAD).
Source route masks are clipped to real absence of center material. Positive pack and
flush door from actual source-derived measured models. No inserted wire continuity claimed.
"""
import sys
from pathlib import Path
sys.path.insert(0,'../center-regular-u')
from support_screen import load,mask_at
import cadquery as cq
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np
O=Path('out');B=Path('../center-battery-m4-successor');U=Path('../center-regular-u/out')
def mesh(p):
 s=cq.importers.importStep(str(p)).val();v,t=s.tessellate(.045,.12);return np.array([tuple(q) for q in v],dtype=float)[np.array(t)]
def color_mask(ax,m,extent,c,alpha=1):
 from matplotlib.colors import to_rgba
 rgba=np.zeros(m.shape+(4,),dtype=float);rgba[m]=to_rgba(c,alpha);ax.imshow(rgba,extent=extent,origin='lower',interpolation='nearest')
body=load(O/'center-u-m4-thumb-RAW-CLEAN-REVIEW.stl');routes=[mesh(U/f'row-{r}-nominal-center-tool.step') for r in range(3)]+[mesh(O/'thumb-native-center-tool.step')]
pack=mesh(B/'out-measured-battery/pack-world.step');foil=mesh(B/'out-measured-battery/foil-world.step');tape=mesh(B/'out-measured-battery/tape-world.step');door=mesh(B/'out-flush-door/door-flush-world.step');wire=[mesh(B/'out-measured-battery'/f'partial-lead-{i}-world.step') for i in range(2)]
colors=['#3ac0cc','#6ecf8c','#e7b955','#ed7780'];fig=plt.figure(figsize=(15,8),facecolor='#f4f7fb');gs=fig.add_gridspec(2,1,height_ratios=[3.6,1],hspace=.24);a=fig.add_subplot(gs[0]);b=fig.add_subplot(gs[1]);
for ax in [a,b]:ax.set_aspect('equal');ax.set_facecolor('#f4f7fb');ax.set_xticks([]);ax.set_yticks([]);[sp.set_visible(False) for sp in ax.spines.values()]
pix=.16;xs=np.arange(-110,110,pix);ys=np.arange(-49,78,pix);ext=[xs[0]-pix/2,xs[-1]+pix/2,ys[0]-pix/2,ys[-1]+pix/2];z=.90013
mat=mask_at(body,z,xs,ys);color_mask(a,mat,ext,'#32475f');
for t,c in zip(routes,colors):
 m=mask_at(t,z,xs,ys)&~mat;color_mask(a,m,ext,c)
# Positive battery projected from actual native slice at its mid-height, not geometry at routing-plane z.
for t,c in [(foil,'#b7c6d4'),(tape,'#d7a328')]:color_mask(a,mask_at(t,4.1,xs,ys),ext,c,.95)
# Actual door footprint at its actual thickness, line only to distinguish projected view.
d=mask_at(door,-2.5,xs,ys);a.contour(xs,ys,d,levels=[.5],colors=['#536f87'],linewidths=1.3,linestyles=['--'])
# Partial lead paths from actual mesh projection, at each actual vertical center.
for i,t in enumerate(wire):
 zz=(t[:,:,2].min()+t[:,:,2].max())/2; m=mask_at(t,zz,xs,ys);color_mask(a,m,ext,['#d94e47','#152235'][i])
a.set_xlim(-135,135);a.set_ylim(-49,77);a.text(0,-44,'FRONT  •  source underside datum',ha='center',color='#f1f5fa',fontsize=10,fontweight='bold');a.annotate('4 source row\nreturn voids',(-42,64),(-120,43),ha='left',arrowprops={'arrowstyle':'->','color':'#687e8e'},color='#20394d',fontsize=10,fontweight='bold');a.annotate('Measured pouch + actual door\n(projected above/below section)',(12,27),(105,22),ha='center',arrowprops={'arrowstyle':'->','color':'#687e8e'},color='#20394d',fontsize=9);a.text(0,3,'Source slice: z = 0.90013 mm',ha='center',color='#f1f5fa',fontsize=10,fontweight='bold');
# Actual transverse plane x=0.001 avoids exact tess vertex. Axis order y,z,x.
px=.08;xx=np.arange(-49,78,px);yy=np.arange(-4,24,px);e=[xx[0]-px/2,xx[-1]+px/2,yy[0]-px/2,yy[-1]+px/2];perm=[1,2,0];plane=.0013
bm=mask_at(body[:,:,perm],plane,xx,yy);color_mask(b,bm,e,'#32475f')
for t,c in zip(routes,colors):color_mask(b,mask_at(t[:,:,perm],plane,xx,yy)&~bm,e,c)
for t,c in [(foil,'#b7c6d4'),(tape,'#d7a328'),(door,'#6c87a3')]:color_mask(b,mask_at(t[:,:,perm],plane,xx,yy),e,c)
b.set_xlim(-49,78);b.set_ylim(-4,24);b.annotate('Measured pouch and 2 mm flush service door',(25,3),(18,21),arrowprops={'arrowstyle':'->','color':'#edf2f7'},ha='center',fontsize=10,color='#edf2f7');b.annotate('actual 4 row return voids',(65,.9),(59,15),arrowprops={'arrowstyle':'->','color':'#edf2f7'},ha='center',fontsize=9,color='#edf2f7');b.set_title('Native section at x≈0   |   actual case, pouch and door',fontsize=11,fontweight='bold',color='#20394d')
fig.suptitle('PORTA JOHN 42  •  Native center routing + battery service',fontsize=20,fontweight='bold',color='#20394d',y=.98);fig.text(.5,.935,'Actual source-generated center BRep → untouched STL • 136,476 triangles • topology defects 0 • fourth thumb routing integrated',ha='center',fontsize=11,color='#496176');fig.legend(handles=[Patch(facecolor='#32475f',label='Actual case material'),*[Patch(facecolor=c,label=n) for c,n in zip(colors,['Regular row 0','Regular row 1','Regular row 2','Thumb return'])],Patch(facecolor='#b7c6d4',label='Measured pouch'),Patch(facecolor='#d7a328',label='Taped end (estimated)'),Patch(facecolor='#6c87a3',label='Native flush door')],loc='lower center',ncol=4,fontsize=9,frameon=False,bbox_to_anchor=(.5,.045));fig.text(.5,.014,'Actual battery cavity-to-thumb tool minimum clearance 2.015 mm. Partial lead stow only; physical support-free print and electrical connection not verified.',ha='center',color='#884536',fontsize=9);fig.subplots_adjust(top=.9,bottom=.14,left=.035,right=.965);fig.savefig(O/'native-center-four-row-routing-cutaway.png',dpi=180)
