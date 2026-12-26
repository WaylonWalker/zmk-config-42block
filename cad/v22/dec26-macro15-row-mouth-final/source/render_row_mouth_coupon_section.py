"""Actual raw source-native coupons in cross section; lower lip comparison."""
from pathlib import Path
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np
from support_screen import load,mask_at
D=Path('row-mouth-fit-coupon');ys=np.arange(-2,2,.025);zs=np.arange(-.3,3.15,.025);a=mask_at(load(D/'old-0p87-mouth-PRINT-REVIEW.stl')[:,:,[1,2,0]],.00013,ys,zs);b=mask_at(load(D/'new-1p6-mouth-PRINT-REVIEW.stl')[:,:,[1,2,0]],.00013,ys,zs);fig,axs=plt.subplots(1,2,figsize=(12,6),facecolor='#101923');ext=(ys[0],ys[-1],zs[0],zs[-1]);cmap=ListedColormap(['#243444','#a7c5cd','#f5aa6c'])
for ax,m,ttl,w in zip(axs,[a.astype(int),b.astype(int)+2*(a&~b).astype(int)],['Old round row channel','New lower-only access relief'],[.87178,1.6]):
 ax.imshow(m,extent=ext,origin='lower',interpolation='nearest',cmap=cmap,vmin=0,vmax=2);ax.set_title(ttl,color='white',fontsize=15);ax.tick_params(colors='white');ax.set_aspect('equal');ax.axhline(0,color='#f0bd88',ls=':',lw=1); ax.annotate('',xy=(-w/2,-.12),xytext=(w/2,-.12),arrowprops={'arrowstyle':'<->','color':'white','lw':1.6});ax.text(0,-.27,f'{w:.3g} mm mouth',color='white',ha='center',fontsize=11);ax.set_xlabel('Transverse width (mm)',color='white');ax.set_ylabel('Z (mm)',color='white');circle=plt.Circle((0,.4),.4,fc='none',ec='#ef9e62',lw=1.5);ax.add_patch(circle)
axs[1].annotate('Only extra lower lip\nremoved at Z ≤ .30 mm',xy=(.68,.15),xytext=(.8,.85),color='white',fontsize=10,arrowprops={'arrowstyle':'->','color':'#f5aa6c'},bbox={'boxstyle':'round,pad=.2','fc':'#101923'});fig.suptitle('Actual native wire-access coupon section',color='white',fontsize=20,fontweight='bold');fig.text(.06,.025,'Same upper Ø2 route; lower opening widened only. Orange circle: ideal assumed Ø0.8 mm wire. Orange patch: actual material removed.\nLocal ideal insertion D1.0/1.2/1.4 clears new, clips old; physical print/wire test pending. No original MX negative altered.',color='white',fontsize=10);fig.tight_layout(rect=[0,.18,1,.93]);fig.savefig('visual/row-mouth-actual-native-section.png',dpi=150,facecolor=fig.get_facecolor(),bbox_inches='tight')
