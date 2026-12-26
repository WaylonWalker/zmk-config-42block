from matplotlib import pyplot as plt
from matplotlib.patches import Polygon,Rectangle,Circle,FancyArrowPatch
from registered_scarf_v2 import Register,offsets,base_x
import numpy as np
r=Register();BG='#f3f5f9';INK='#182739';C='#e99336';S='#91c7e6';G='#21846b';M='#5a6574'
f=plt.figure(figsize=(15,9),facecolor=BG)
f.text(.045,.94,'PORTA JOHN  /  self-registering direct scarf',fontsize=28,weight='bold',color=INK)
f.text(.045,.895,'Integral geometry sets alignment. Two identical M4×8 screws clamp, not locate.',fontsize=15,color='#596f83')
# top view along local seam; exaggerated offsets, native profiles at crossing z9
a=f.add_axes([.06,.54,.88,.27]);a.axis('off');a.set_aspect('equal')
y=np.linspace(-r.body_w,r.body_w,800);xc=np.array([offsets(float(v),r,False) for v in y]);xs=np.array([offsets(float(v),r,True) for v in y])
a.add_patch(Polygon([(-r.body_w,-8),(r.body_w,-8)]+list(zip(y[::-1],xc[::-1])),fc=C,ec=INK,lw=1.2))
a.add_patch(Polygon([(-r.body_w,8),(r.body_w,8)]+list(zip(y[::-1],xs[::-1])),fc=S,ec=INK,lw=1.2))
for sy in r.screw_y:
 a.add_patch(Circle((sy,2.5),2,fc=M,ec=INK,lw=.8))
 a.add_patch(FancyArrowPatch((sy,5.5),(sy,-3.0),arrowstyle='-|>',mutation_scale=13,color=INK,lw=1.2))
a.annotate('PRIMARY  •  tapered rib\n0.25 mm per side (B coupon)',xy=(r.primary_loc_y,1.8),xytext=(-23,11.5),ha='center',fontsize=11,arrowprops=dict(arrowstyle='-',color=INK),color=INK)
a.annotate('SECONDARY  •  longer pocket\nextra ±0.8 mm along Y',xy=(r.float_loc_y,1.8),xytext=(23,11.5),ha='center',fontsize=11,arrowprops=dict(arrowstyle='-',color=INK),color=INK)
a.text(0,-11.3,'Plan section at z=9 mm — local 52 mm-wide calibration pair; actual station spacing can be much larger',ha='center',fontsize=11,color=INK)
a.text(-10,6.4,'M4 clamp',ha='center',size=10,color=INK);a.text(10,6.4,'Floating screw slot',ha='center',size=10,color=INK)
a.set_xlim(-30,30);a.set_ylim(-13,15)
# XZ cross section through datum
b=f.add_axes([.06,.09,.43,.39]);b.axis('off');b.set_aspect('equal')
zs=[0,.8,1,5,15,21]
def ef(z):return .3*max(0,1-z/.8)
m=[(base_x(z,r)-ef(z),z) for z in zs];w=[(base_x(z,r)+ef(z),z) for z in zs]
b.add_patch(Polygon([(-9,0),m[0],*m[1:],(-9,21)],fc=C,ec=INK,lw=1.2))
b.add_patch(Polygon([w[0],(9,0),(9,21),w[-1],*w[-2::-1]],fc=S,ec=INK,lw=1.2))
b.annotate('Opposed 40° upper / lower\nshoulders register height',xy=(base_x(17,r),17),xytext=(-11,25),fontsize=11,arrowprops=dict(arrowstyle='-',color=INK),color=INK,ha='left')
b.annotate('0.3 mm first-layer relief per part\nfade by 0.8 mm Z',xy=(0,.4),xytext=(-13,-5.5),fontsize=11,arrowprops=dict(arrowstyle='-',color=INK),color=INK)
b.annotate('Direct scarf face clamps\nnormal to angled screw',xy=(base_x(9,r),9),xytext=(-14,11.5),fontsize=11,arrowprops=dict(arrowstyle='-',color=INK),color=INK)
b.text(0,29,'SECTION AT HARD DATUM',size=13,weight='bold',ha='center',color=INK)
b.set_xlim(-15,15);b.set_ylim(-7,30)
# table and tolerance key
c=f.add_axes([.51,.11,.44,.36]);c.axis('off')
c.text(0,1,'PRINT THE THREE FIT PAIRS',fontsize=14,weight='bold',color=INK,va='top')
for y0,lab,cl in [(.83,'A / tight','±0.15 mm Y travel'),(.68,'B / start here','±0.25 mm Y travel'),(.53,'C / looser','±0.35 mm Y travel')]:
 c.add_patch(Rectangle((0,y0-.05),.96,.12,fc='#dcece8' if 'start' in lab else '#e1e7ef',ec='none'))
 c.text(.025,y0,lab,fontsize=12,weight='bold',va='center',color=INK);c.text(.53,y0,cl,fontsize=12,va='center',color=INK)
c.text(0,.38,'• Z: no free motion at 0.025 mm scan grid once seated.\n• B: simulated pitch error ±0.8 mm still seats with screws.\n• Forced out-of-seat X/Z positions show interference —\n  re-seat, do not use screw force as an alignment tool.\n• Native roof max ~40.05°; no flat off-bed roofs.',fontsize=11.7,color=INK,va='top')
f.text(.045,.025,'Analytic and CAD fit proof on generic registration coupons; printer, hardware, full native case positioning and strength still require verification.',fontsize=10.5,color='#596f83')
f.savefig('direct-registered-m4-alignment.png',dpi=155,facecolor=BG)
