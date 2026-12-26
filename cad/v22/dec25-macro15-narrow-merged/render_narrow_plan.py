"""Actual native stock/trunk projection before/after, nominal keywell/M4
dimensions overlaid; not final full body until complete native proof."""
from narrow_merged import *
import numpy as np,matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.patches import Rectangle,Circle
p=Narrow();new=narrow_shared(p)[0];old=cq.importers.importStep('merged-trunk-v1/merged-native-routing-tool.step').val()
oldstock=rounded(134,141,6,0,18,0,(-91+50)/2);newstock=blank(p)
fig,axs=plt.subplots(1,2,figsize=(11.5,8.4),facecolor='#f8fafc',layout='constrained')
def proj(ax,s,c,alpha=1):
 vv,tt=s.tessellate(.1,.15);v=np.array([q.toTuple() for q in vv]);ax.add_collection(PolyCollection(v[np.array(tt)][:,:,:2],facecolors=c,edgecolors='none',alpha=alpha))
for ax,s,t,title,xl,xr,back in [(axs[0],oldstock,old,'BEFORE · 134 × 141 mm',-67,67,50),(axs[1],newstock,new,'AFTER · 116 × 148 mm',p.stock_left,p.stock_right,p.back_y)]:
 proj(ax,s,'#e2e9ef');proj(ax,t,'#b09cda',.95)
 ax.add_patch(Rectangle((-49,-19),98,60,fill=False,ls='--',edgecolor='#5c7389',lw=1.1))
 for y in [-8,11,30]:
  for x in [-38,-19,0,19,38]:ax.add_patch(Rectangle((x-8.25,y-8.25),16.5,16.5,facecolor='#f7fafc',edgecolor='#8499a9',lw=.7))
 for k,color in [('nRF','#b3c6d9'),('battery','#b1cfb6')]:
  proj(ax,cq.importers.importStep('horizontal-slack/'+k+'.step').val(),color,.65)
 fast=[(-60,-83),(-60,43),(60,-83),(60,43)] if ax is axs[0] else mounts(p)
 for x,y in fast:ax.add_patch(Circle((x,y),6,edgecolor='#496176',fill=False,ls='--'));ax.add_patch(Circle((x,y),2.25,facecolor='#496176'))
 ax.annotate('',(xl,-98),(xr,-98),arrowprops=dict(arrowstyle='<->',color='#52697f'));ax.text((xl+xr)/2,-102,f'{xr-xl:g} mm',ha='center',fontsize=12,fontweight='bold')
 ax.set(xlim=(-76,72),ylim=(-107,61),aspect='equal');ax.axis('off');ax.set_title(title,fontsize=15,color='#183c56',fontweight='bold')
axs[0].annotate('18mm each side of keywell',xy=(-58,22),xytext=(-43,12),fontsize=9,color='#9c4231',arrowprops=dict(arrowstyle='->',color='#9c4231'),bbox=dict(facecolor='white',edgecolor='none'))
axs[1].annotate('1.5mm wall to keywell\n+4mm outer wall',xy=(-53,20),xytext=(-40,4),fontsize=10,color='#245b4e',fontweight='bold',arrowprops=dict(arrowstyle='->',color='#245b4e'),bbox=dict(facecolor='white',edgecolor='none'))
axs[1].annotate('8mm right keywell margin',xy=(53,25),xytext=(32,13),fontsize=9,color='#245b4e',arrowprops=dict(arrowstyle='->',color='#245b4e'),bbox=dict(facecolor='white',edgecolor='none'))
axs[1].annotate('M4 stations moved out\nof side gap',xy=(-38,49.5),xytext=(0,54),ha='center',fontsize=9,color='#3d5067',arrowprops=dict(arrowstyle='->',color='#3d5067'),bbox=dict(facecolor='white',edgecolor='none'))
fig.suptitle('Macro15 • remove unused lateral stock',fontsize=20,fontweight='bold',color='#19374d')
fig.text(.5,.02,'Actual native projected stock & deep routing tools; keywell/fastener positions overlaid.\n9.1% less footprint area, despite rear band +7mm for clear M4/row wiring. Hardware fit review underway.',ha='center',fontsize=10,color='#4d6278')
fig.savefig('visual/narrow-merged-native-plan-before-after.png',dpi=160,bbox_inches='tight')
