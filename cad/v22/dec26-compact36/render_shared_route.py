"""Actual native compact shared channel vs blocked original-style U route plan."""
from family import *
from render_family import boundary_from_stock,rect
from compact_route_screen import CR
from compact_screen import candidate
from OCP.BRepAlgoAPI import BRepAlgoAPI_Section
from OCP.gp import gp_Pln,gp_Pnt,gp_Dir
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Rectangle
from pathlib import Path
f=candidate(16.5);s=cq.importers.importStep('shared-route/shared-center-route.step').solids().val();q=cq.importers.importStep('shared-route/shared-center-route-guard.step').solids().val();stock=boundary_from_stock(Path('proof-16.5/narrow36/stock.step'));fig,ax=plt.subplots(figsize=(12,9),facecolor='#f4f3ef');ax.set_facecolor('#f4f3ef');ax.add_patch(Polygon(stock,closed=True,facecolor='#dce4e7',edgecolor='#344e60',lw=1.2))
for k in locations(f):ax.add_patch(Polygon(rect(k),closed=True,facecolor='#b6c5ce' if k['profile']=='standard' else '#d6a76d',edgecolor='#526776',linewidth=.65,alpha=.7))
ax.add_patch(Rectangle((-24,10),48,30,facecolor='#b0c8a6',edgecolor='#4f8351',alpha=.85));ax.add_patch(Rectangle((-29.5,5),69.25,38.5,fill=False,edgecolor='#4f8351',linestyle=':',lw=1.2));ax.text(0,25,'Battery\nkeepout',ha='center',va='center',fontsize=11,color='#2b5a3c')
for j in [0,1,2]:
 ps=CR.pts(j,join=True);x=[a-(16.5 if a>0 else -16.5) for a,b,c in ps];y=[b for a,b,c in ps];ax.plot(x,y,ls='--',lw=1.15,color='#bc6562',alpha=.8)
plane=gp_Pln(gp_Pnt(0,0,.9),gp_Dir(0,0,1))
for sh,col,w in [(q,'#8bb9a5',1),(s,'#188760',2.2)]:
 op=BRepAlgoAPI_Section(sh.wrapped,plane);op.Build();ed=cq.Shape.cast(op.Shape()).Edges()
 for e in ed:
  pts=e.sample(max(2,int(e.Length()/.6)+1))[0];ax.plot([p.x for p in pts],[p.y for p in pts],color=col,lw=w)
ax.annotate('Native shared crossbar\n3×1mm straight wire lanes',xy=(0,48.5),xytext=(-60,82),fontsize=10,color='#18684e',arrowprops=dict(arrowstyle='->',color='#18684e'));ax.annotate('Right leg clears battery lobe',xy=(44,25),xytext=(74,3),fontsize=10,color='#18684e',arrowprops=dict(arrowstyle='->',color='#18684e'));ax.text(-145,-118,'Red dashed: original-style U routes (blocked by battery at compact width).\nGreen: actual redesigned native shared channel, lighter green .4mm radial guard.',fontsize=10,color='#344e60');ax.set_xlim(-155,158);ax.set_ylim(-128,97);ax.axis('off');ax.set_aspect('equal');fig.suptitle('PORTA JOHN / Compact 289 mm shared wiring corridor',fontsize=22,fontweight='bold',color='#1b2932');fig.tight_layout(rect=(0,0,1,.95));fig.savefig('porta-john-compact-shared-route.png',dpi=180,bbox_inches='tight',facecolor=fig.get_facecolor())
