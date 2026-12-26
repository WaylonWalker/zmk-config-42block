"""Dimensioned engineering diagram of generic native stepped lap, not actual case release."""
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Rectangle,FancyArrowPatch,Circle
from front_vertical_lap_coupon import Lap
p=Lap();fig=plt.figure(figsize=(13.5,8),facecolor='#f7f8fa');fig.suptitle('Porta John • direct vertical M4 stepped lap',fontsize=21,fontweight='bold',x=.055,ha='left',y=.965,color='#162c42')
fig.text(.055,.905,'Same M4×8 socket head from underneath • no separate connector • designed to preserve recovered source groove',fontsize=11,color='#41566b')
ax=fig.add_axes([.055,.15,.55,.70]);ax.set_aspect('equal');ax.set_xlim(-16,16);ax.set_ylim(-4.5,25.5);ax.axis('off');
blue='#619ad2';orange='#edb86a';dark='#283845';brass='#b58338';line='#5b6977'
# XZ central screw plane, center wraps lower/upper around integral upper side lap.
center=[(-15,0),(-.2,0),(-.2,9.25),(-9.45,9.25),(-9.45,13.75),(-.05,23),(-15,23)];side=[(.2,0),(15,0),(15,23),(.2,23),(-9.2,13.5),(-9.2,9.5),(.2,9.5)]
ax.add_patch(Polygon(center,closed=True,color=blue,alpha=.88));ax.add_patch(Polygon(side,closed=True,color=orange,alpha=.90))
# Native printed side supporting rails shown behind center-plane section.
ax.add_patch(Polygon([(.2,0),(-9.2,9.5),(-9.2,13.5),(.2,13.5)],closed=True,facecolor='none',edgecolor='#8b5b23',hatch='///',linestyle='--',lw=1.2))
# Screw and cavities central XZ; graphic is section silhouette.
x=p.x;seat=p.seat;face=p.interface
ax.add_patch(Rectangle((x-3.75,0),7.5,seat,color='#f7f8fa',zorder=4));ax.add_patch(Rectangle((x-2.5,seat),5,face-seat,color='#f7f8fa',zorder=4));ax.add_patch(Rectangle((x-2.8,face),5.6,4.4,color='#f7f8fa',zorder=4))
ax.add_patch(Polygon([(x-2.8,face+4.4),(x+2.8,face+4.4),(x+.05,face+7.15),(x-.05,face+7.15)],closed=True,color='#f7f8fa',zorder=4))
ax.add_patch(Rectangle((x-3.15,face),6.3,4,facecolor=brass,edgecolor='#755323',lw=.8,zorder=5));ax.add_patch(Rectangle((x-2,seat),4,8,facecolor='#677984',edgecolor=dark,lw=.8,zorder=6));ax.add_patch(Rectangle((x-3.5,seat-4),7,4,facecolor='#677984',edgecolor=dark,lw=.8,zorder=6));ax.add_patch(Rectangle((x-1.5,seat-4),3,2,facecolor='#26323a',zorder=7))
ax.add_patch(Rectangle((-15,-3),30,3,facecolor='#c5cbd4',edgecolor='#778698',lw=1));ax.text(9,-1.5,'bottom plate',va='center',ha='center',fontsize=9,color=dark)
ax.annotate('M4×8 steel SHCS',xy=(x,seat-1),xytext=(-15,2.5),arrowprops=dict(arrowstyle='->',color=dark),fontsize=9,color=dark,ha='left')
ax.annotate('4 mm engagement\nshort heat-set insert',xy=(x+2.5,face+2),xytext=(4,17.2),arrowprops=dict(arrowstyle='->',color=dark),fontsize=9,color=dark,ha='left')
ax.annotate('Integral side lap /\n45° support rails behind section',xy=(-8.4,10.5),xytext=(-15,16.7),arrowprops=dict(arrowstyle='->',color=dark),fontsize=9,color=dark,ha='left')
ax.annotate('Upper return restores\noriginal exterior seam',xy=(-.7,22),xytext=(4,24.5),arrowprops=dict(arrowstyle='->',color=dark),fontsize=9,color=dark,ha='left')
ax.text(-14.8,24.4,'A  •  cross-section through screw',fontsize=12,fontweight='bold',color='#162c42')
ax.text(-14,20.5,'CENTER',fontsize=11,fontweight='bold',color='#1c4f84');ax.text(7,20.5,'SIDE',fontsize=11,fontweight='bold',color='#8a5918')
ax.add_patch(FancyArrowPatch((x,-4.2),(x,-.2),arrowstyle='-|>',mutation_scale=12,lw=1.3,color='#2b6481'));ax.text(x+1.0,-4.1,'hex driver from below',fontsize=8.5,color='#2b6481')
# YZ supporting shelf view at x=-5, rails join main side in sections behind.
bx=fig.add_axes([.64,.47,.32,.37]);bx.set_aspect('equal');bx.set_xlim(-8,8);bx.set_ylim(-.5,16);bx.axis('off')
bx.add_patch(Rectangle((-6.4,9.5),12.8,4,facecolor=orange,edgecolor='#8b5b23'))
for y in [-6.4,4.35]:bx.add_patch(Rectangle((y,4.5),2.05,5,facecolor=orange,edgecolor='#8b5b23',hatch='///'))
bx.add_patch(Rectangle((-2.8,9.5),5.6,4.4,facecolor='#f7f8fa',zorder=2));bx.add_patch(Rectangle((-3.15,9.5),6.3,4,facecolor=brass,edgecolor='#755323',zorder=3));bx.add_patch(Rectangle((-2,5.5),4,8,facecolor='#677984',edgecolor=dark,zorder=4))
bx.add_patch(FancyArrowPatch((-4.35,3),(4.35,3),arrowstyle='<->',mutation_scale=11,color=dark));bx.text(0,2.2,'8.7 mm designed bridge',ha='center',fontsize=8.5,color=dark)
bx.text(-7.7,15.3,'B  •  transverse bridge between rails',fontsize=11,fontweight='bold',color='#162c42');bx.text(-7,0.2,'Side prints with rail roots on bed; bridge is bounded.',fontsize=8.2,color='#41566b')
# QA block
cx=fig.add_axes([.64,.13,.33,.27]);cx.axis('off');cx.text(0,1,'Native CAD proof',fontsize=12,fontweight='bold',color='#162c42')
for i,t in enumerate(['✓ all guard and hardware clashes = 0','✓ 44.7° designed rail / upper-return slopes','✓ 8.7 mm bounded bridge, 1.25 mm seat ledge','✓ lateral insertion and removal clear','✓ 100% mock bottom cover mouth coverage','○ actual source location and physical print pending']):cx.text(0,.86-i*.145,t,fontsize=9.5,color='#245b4c' if t.startswith('✓') else '#975c17')
fig.text(.055,.045,'Generic fit coupon • nominal dimensions in mm • true source location still being cleared against original access and wiring features.',fontsize=10,color='#627488')
fig.savefig('front-vertical-lap-coupon/stepped-lap-diagram.png',dpi=150,bbox_inches='tight',pad_inches=.12)
