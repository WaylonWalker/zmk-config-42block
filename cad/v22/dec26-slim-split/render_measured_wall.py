"""Native section wall-distance diagram, exact BRep extrema measurement."""
from family import *
from family_rim import build_rim
from OCP.BRepAlgoAPI import BRepAlgoAPI_Section
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from OCP.gp import gp_Pln,gp_Pnt,gp_Dir
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
n='wide36';z=22.99;s=cq.importers.importStep('stock-proof/wide36/right-stock.step').solids().val();t,_=build_rim(n);t=split_native_transform(t,n)
plane=gp_Pln(gp_Pnt(0,0,z),gp_Dir(0,0,1))
def sec(q):
 op=BRepAlgoAPI_Section(q.wrapped,plane);op.Build();return cq.Shape.cast(op.Shape())
a,b=sec(s),sec(t);d=BRepExtrema_DistShapeShape(a.wrapped,b.wrapped);d.Perform();assert d.IsDone()
x=d.PointOnShape1(1);y=d.PointOnShape2(1);p=(x.X(),x.Y());q=(y.X(),y.Y());v=d.Value()
fig,axs=plt.subplots(1,2,figsize=(13,6.3),facecolor='#f4f3ef');fig.suptitle('PORTA JOHN / True native minimum top wall',fontsize=23,fontweight='bold',color='#1b2932')
for ax in axs:
 for sh,col in [(a,'#344e60'),(b,'#b26b3a')]:
  for e in sh.Edges():
   ps=e.sample(max(3,int(e.Length()/.4)+1))[0];ax.plot([k.x for k in ps],[k.y for k in ps],lw=1.7,color=col)
 ax.plot([p[0],q[0]],[p[1],q[1]],color='#2e9276',lw=2.5,marker='o',ms=3)
 ax.set_aspect('equal');ax.set_facecolor('#f4f3ef');ax.grid(alpha=.1);ax.set_xlabel('X (mm)');ax.set_ylabel('Y (mm)')
axs[0].set_title('Actual native section, z=22.99 mm');axs[0].set_xlim(30,170);axs[0].set_ylim(-50,75)
axs[1].set_title('Exact nearest native curve points');mx=(p[0]+q[0])/2;my=(p[1]+q[1])/2;axs[1].set_xlim(mx-7,mx+7);axs[1].set_ylim(my-7,my+7);axs[1].annotate(f'{v:.3f} mm actual',xy=(mx,my),xytext=(mx-5,my+4),fontsize=13,fontweight='bold',color='#2e9276',arrowprops=dict(arrowstyle='->',color='#2e9276'))
fig.text(.5,.025,'Dark = actual rounded stock section  /  orange = true 1mm cap-well rim  /  green = closest distance. No mesh approximation in measured distance.',ha='center',fontsize=10,color='#344e60');fig.tight_layout(rect=(0,.055,1,.92));fig.savefig('porta-john-slim-split-measured-wall.png',dpi=180,bbox_inches='tight',facecolor=fig.get_facecolor());Path('measured-wall-diagram.json').write_text(json.dumps(dict(z_mm=z,minimum_land_mm=v,stock_point=p,rim_point=q),indent=2));print(v,p,q)
