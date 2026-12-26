"""Actual STL side section, showing upright print direction."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
from support_screen import load,mask_at
t=load(Path('out-peaked/case-PRINT.stl'))[:,:,[1,2,0]]
ys=np.arange(-23,19.05,.05);zs=np.arange(-.2,24.05,.05)
m=mask_at(t,4.20013,ys,zs)
fig,ax=plt.subplots(figsize=(9,6),facecolor='#f5f7fb')
ax.set_facecolor('#f5f7fb')
rgba=np.zeros((*m.shape,4));rgba[m]=[.18,.40,.66,1]
ax.imshow(rgba,extent=[ys[0]-.025,ys[-1]+.025,zs[0]-.025,zs[-1]+.025],origin='lower',interpolation='nearest')
ax.plot([-24,20],[0,0],lw=5,c='#64748b',solid_capstyle='round')
ax.text(-22,-1.4,'BUILD PLATE • z=0',fontsize=11,color='#475569')
ax.annotate('Layer direction',xy=(-24,20),xytext=(-24,3),arrowprops=dict(arrowstyle='-|>',lw=2,color='#0d9488'),rotation=90,va='bottom',ha='center',fontsize=11,color='#0d9488')
ax.annotate('Cap opening up',xy=(0,15.5),xytext=(-7,25),arrowprops=dict(arrowstyle='->',color='#475569'),fontsize=11,ha='center')
ax.annotate('Socket roof / bridge\n(max 8.6 mm over full model)',xy=(3,2.55),xytext=(-5,-5),arrowprops=dict(arrowstyle='->',color='#475569'),fontsize=10,ha='center')
ax.annotate('45° open wire groove',xy=(10.28,1.9),xytext=(14,6),arrowprops=dict(arrowstyle='->',color='#475569'),fontsize=10,ha='left')
ax.set(xlim=(-27,27),ylim=(-7,29),aspect='equal');ax.axis('off')
fig.suptitle('PRINT UPRIGHT • ACTUAL SECTION +4.2 MM THROUGH KEY',fontweight='bold',fontsize=16,color='#0f172a',y=.96)
fig.text(.5,.065,'Geometric support screen only; no physical print or slicer verification.',ha='center',fontsize=10,color='#475569')
fig.savefig('print-direction.png',dpi=155,bbox_inches='tight',facecolor=fig.get_facecolor())
