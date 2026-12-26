from matplotlib import pyplot as plt
from matplotlib.patches import Polygon,Rectangle,FancyArrowPatch,Circle
import numpy as np,math
from direct_scarf import Joint
p=Joint(slope=math.tan(math.radians(25)),z_cross=16,access_r=4.05,shaft_r=2.5,pilot_length=5.7)
cx=108.58782748387052; n=np.array([p.n.x,p.n.z]); m=np.array([p.up.x,p.up.z]);cross=np.array([cx,16.0])
seat=np.array([cx+p.seat.x,p.seat.z]);face=np.array([cx+p.head_face.x,p.head_face.z]);ins=cross+n*p.seam_gap/2
L=(p.seat.z+5)/p.n.z
BG='#f3f5f9';INK='#182739';C='#e99336';S='#91c7e6';M='#5a6574';BR='#c39234';G='#21846b';WIRE='#b54a3c';PL='#546e8c'
f=plt.figure(figsize=(15,9),facecolor=BG)
f.text(.04,.94,'PORTA JOHN  /  hidden rear underside fastener',fontsize=28,weight='bold',color=INK)
f.text(.04,.895,'Same M4×8 socket cap, direct into center. Shallow underside tunnel climbs above the original wire row.',fontsize=14,color='#596f83')
a=f.add_axes([.05,.22,.68,.62]);a.axis('off');a.set_aspect('equal')
def axrect(pt,dir,l,r):return [pt-m*r,pt+m*r,pt+dir*l+m*r,pt+dir*l-m*r]
# schematic local seam scarf (exact dimensions from selected candidate; bounded diagram)
zlist=[0,8,12,20,22.3,23]
ds=[0,0,-4*p.slope,4*p.slope,0,0]
m1=[(cx+d-.2,z) for d,z in zip(ds,zlist)];m2=[(cx+d+.2,z) for d,z in zip(ds,zlist)]
a.add_patch(Polygon([(94,0),*m1,(94,23)],fc=C,ec=INK,lw=1.0));a.add_patch(Polygon([*m2,(168,23),(168,0)],fc=S,ec=INK,lw=1.0))
# tunnel plan section showing approximate cylindrical envelope, exact roof profile separately
a.add_patch(Polygon(axrect(seat-n*L,n,L,p.access_r),fc=BG,ec=INK,lw=.7))
a.add_patch(Polygon(axrect(seat,n,p.grip+.15,p.shaft_r),fc=BG,ec=INK,lw=.5))
a.add_patch(Polygon(axrect(ins,n,p.pilot_length,p.pilot_r),fc=BG,ec=INK,lw=.5))
for sg in (-1,1):
 a.add_patch(Polygon([ins+m*sg*2,ins+m*sg*3.15,ins+n*4+m*sg*3.15,ins+n*4+m*sg*2],fc=BR,ec=INK,lw=.55))
a.add_patch(Polygon(axrect(face,n,p.head_h,p.head_r),fc=M,ec=INK,lw=.7));a.add_patch(Polygon(axrect(seat,n,p.screw_length,p.shank_r),fc=M,ec=INK,lw=.7))
a.add_patch(Polygon(axrect(face,n,1.2,1.5),fc=BG,ec=INK,lw=.4))
# bottom plane drawn over tunnel projection outside case; plate schematic
a.add_patch(Rectangle((93,-4),76,1.4,fc=PL,ec=INK,lw=.8,alpha=.8))
a.text(131,-5.8,'3 mm bottom plate hides underside driver opening after assembly',ha='center',color=PL,size=11.5,weight='bold')
a.plot([94,168],[0,0],ls='--',color=INK,lw=.6)
# selected wire guard band in section as illustrative height, not exact swept silhouette
a.add_patch(Rectangle((97.9,.1),12.95,2.6,fc=WIRE,alpha=.28,ec=WIRE,lw=.65))
a.text(104,.9,'wire guard',ha='center',color=WIRE,fontsize=10,weight='bold')
a.add_patch(FancyArrowPatch(tuple(face-n*31),tuple(face-n*1.8),arrowstyle='-|>',mutation_scale=15,color=G,lw=1.4))
a.annotate('Same M4×8 socket cap\ndeep inside stock',xy=face+m*2.2,xytext=(116,26),arrowprops=dict(arrowstyle='-',color=INK),fontsize=11,color=INK)
a.annotate('Short example heat-set insert',xy=ins+m*3.15,xytext=(93,29),arrowprops=dict(arrowstyle='-',color=INK),fontsize=11,color=INK)
a.annotate('25° access axis, below-plate approach',xy=(144,3.7),xytext=(137,14.4),arrowprops=dict(arrowstyle='-',color=INK),fontsize=11,color=INK)
a.text(99,17,'CENTER',color='#a55f17',weight='bold',size=12)
a.text(153,18,'SIDE',color='#247bb4',weight='bold',size=12)
a.set_xlim(90,169);a.set_ylim(-8,31)
b=f.add_axes([.76,.39,.2,.34]);b.axis('off');b.set_aspect('equal')
# roof target in tilted bore cross section, exact analytical angle based world m.z.
rr=p.access_r;theta=math.asin(math.sin(math.atan(.84))/p.up.z);q=rr*math.cos(theta);v=rr*math.sin(theta);ap=v+q/math.tan(theta)
pts=[(rr*math.cos(t),rr*math.sin(t)) for t in [theta-i*(math.pi+2*theta)/90 for i in range(91)]]+[(0,ap)]
b.add_patch(Rectangle((-5,-5),10,12,fc=S,ec=INK,lw=.8));b.add_patch(Polygon(pts,fc=BG,ec=INK,lw=.7));b.add_patch(Circle((0,0),p.head_r,fc=M,ec=INK,lw=.7))
b.text(0,8,'TEARDROP TUNNEL',ha='center',size=12,weight='bold',color=INK);b.text(0,-6.6,'World-Z roof engineered\nfor 40° support angle.',ha='center',size=10,color=INK)
b.set_xlim(-6,6);b.set_ylim(-7,9)
f.text(.75,.31,'Bottom access only',size=13,weight='bold',color=INK)
f.text(.75,.27,'• Rear seam y72.5, z16.\n• No rear face breakout.\n• Mouth center ≈x143, y72.5.\n• Full regular row guard\n  exact clearance passed.\n• Native plate covers mouth.',size=11.5,color=INK,va='top')
f.text(.04,.035,'Exact native stock, V9a tools, full existing source row and native base footprint clearance proof. Full threaded local assembly/locator and cover retention still pending.',size=10.5,color='#596f83')
f.savefig('rear-underside-m4-tunnel-diagram.png',dpi=155,facecolor=BG)
