"""Actual native before and after section comparison; no traced wire overlays."""
from pathlib import Path
import numpy as np
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from support_screen import load,mask_at
old=load(Path('narrow-merged/natural-manifold-successor/case-RAW-REVIEW.stl'));new=load(Path('narrow-merged/natural-manifold-asymmetric-successor/case-RAW-REVIEW.stl'))
xs=np.arange(-59,-15,.15);ys=np.arange(-55,-17,.15);zs=np.arange(0,18.2,.1);fig,axs=plt.subplots(2,2,figsize=(12,10),facecolor='#101923')
def panel(ax,a,ext,title):
 ax.imshow(a,extent=ext,origin='lower',interpolation='nearest',cmap=ListedColormap(['#243444','#a0bcc5']));ax.set_title(title,color='white',fontsize=11);ax.tick_params(colors='#b3c5d3',labelsize=8);ax.set_aspect('equal');[s.set_color('#465e70') for s in ax.spines.values()]
for i,(t,label) in enumerate([(old,'Prior symmetric roof'),(new,'Asymmetric 45° roof')]):
 panel(axs[0,i],mask_at(t,.10013,xs,ys),(xs[0],xs[-1],ys[0],ys[-1]),label+' • actual Z=.10 underside plan');axs[0,i].set_xlabel('X mm',color='white');axs[0,i].set_ylabel('Y mm',color='white')
 panel(axs[1,i],mask_at(t[:,:,[1,2,0]],-39.00013,ys,zs),(ys[0],ys[-1],zs[0],zs[-1]),label+' • actual X=−39 vertical section');axs[1,i].set_xlabel('Y mm',color='white');axs[1,i].set_ylabel('Z mm',color='white')
fig.suptitle('Macro15 natural cable collector • actual native geometry comparison',color='white',fontsize=18,fontweight='bold');fig.text(.06,.02,'New 30×17×14.4 mm radiused cavity replaces the prior pocket from battery-only native predecessor.\nOne connected broad nRF/row/column manifold. Optional cable witnesses are not carved grooves. 3.6mm top skin, 2009.57mm³ extra void.\nPhoto-informed design, not exact original interior replication; physical printing and wiring remain to be tested.',color='white',fontsize=10);fig.tight_layout(rect=[0,.085,1,.95]);fig.savefig('visual/narrow-natural-manifold-asymmetric-section.png',dpi=150,facecolor=fig.get_facecolor(),bbox_inches='tight')
