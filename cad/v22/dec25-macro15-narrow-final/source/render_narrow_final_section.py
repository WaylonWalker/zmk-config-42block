from pathlib import Path
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from support_screen import load, mask_at
D=Path('narrow-merged/final-candidate');t=load(D/'case-RAW-REVIEW.stl');xs=np.arange(-60,58,.15);ys=np.arange(-92,58,.15);zs=np.arange(-.2,18.2,.1)
fig=plt.figure(figsize=(12,10),facecolor='#101923');gs=fig.add_gridspec(3,2,height_ratios=[2.65,1,1],hspace=.38,wspace=.22)
def panel(ax,m,extent,title):
 ax.set_facecolor('#101923');ax.imshow(m,extent=extent,origin='lower',cmap=matplotlib.colors.ListedColormap(['#222f3e','#aacecf']),interpolation='nearest');ax.set_title(title,color='white',fontsize=11);ax.tick_params(colors='#c1d2df',labelsize=8);[s.set_color('#667a8b') for s in ax.spines.values()];ax.set_aspect('equal')
ax=fig.add_subplot(gs[0,:]);panel(ax,mask_at(t,.10013,xs,ys),(xs[0],xs[-1],ys[0],ys[-1]),'Actual CAD underside slice • Z = 0.10 mm • cover removed')
def tag(x,y,s,dx,dy):
 ax.annotate(s,xy=(x,y),xytext=(x+dx,y+dy),color='white',fontsize=9,arrowprops={'arrowstyle':'->','color':'#f3b36f','lw':1.2},bbox={'boxstyle':'round,pad=.28','fc':'#101923','ec':'#586f7c','alpha':.9})
tag(-52.75,20,'Deep row trunk',-20,15);tag(0,-30.4,'Merged column trunk',11,6);tag(12,-55,'Separate battery cavity',10,-19);tag(-36,-70,'nRF service bay',-22,-15)
for x in [-38,-19,0,19,38]:
 for y in [-8,11,30]: ax.plot(x,y,'+',color='#f6b96a',ms=4)
for i,(y,title) in enumerate([(25.00013,'Cross section • row side and key field'),(-30.39987,'Cross section • deep shared trunk'),(-53.49987,'Cross section • battery / electronics')]):
 sec=fig.add_subplot(gs[1+i//2,i%2]);panel(sec,mask_at(t[:,:,[0,2,1]],y,xs,zs),(xs[0],xs[-1],zs[0],zs[-1]),title);sec.set_xlabel('X (mm)',color='#c1d2df',fontsize=8)
ax=fig.add_subplot(gs[2,1]);ax.set_axis_off();ax.text(.02,.95,'Native 15-key review assembly\n116 × 148 × 20 mm overall\n18 mm solid body + separate 2 mm cover\n14.4 mm merged trunk / 3.6 mm top web\n1.5 mm left keywell ligament / 4 mm edge web\n15 exact stock-management markers retained\nSliced directly from corrected raw CAD STL.\nNot a physical print or actual wire fit proof.',va='top',color='white',fontsize=10,linespacing=1.28,transform=ax.transAxes)
fig.suptitle('MX Macro15 — corrected narrow native body',color='white',fontsize=20,y=.97,fontweight='bold');fig.savefig('visual/narrow-final-native-section.png',dpi=150,bbox_inches='tight',facecolor=fig.get_facecolor())
