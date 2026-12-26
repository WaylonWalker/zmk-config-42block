"""Actual layer-section visual of native candidate and baseline, no fake model."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np
from support_screen import load,mask_at
P=Path(sys.argv[1]) if len(sys.argv)>1 else Path('probe')
b=load(P/'baseline.stl');q=load(P/'R1-native-loft-ruled.stl')
fig=plt.figure(figsize=(13,8.8),facecolor='#17252f')
grid=fig.add_gridspec(2,3,height_ratios=[1.1,1],hspace=.32,wspace=.24)
old='#647b85';new='#6ad0d5';rem='#f3b862';bg='#17252f'
def prep(ax,lim):
 ax.set_facecolor(bg);ax.set_aspect('equal');ax.set_xlim(*lim[:2]);ax.set_ylim(*lim[2:]);ax.tick_params(colors='#bcd2df')
 for s in ax.spines.values():s.set_color('#6e8996')
def section(ax,t,z,lim,pix,color):
 x=np.arange(lim[0],lim[1]+pix,pix);y=np.arange(lim[2],lim[3]+pix,pix);m=mask_at(t,z,x,y)
 ax.imshow(m,cmap=ListedColormap([bg,color]),extent=(x[0]-pix/2,x[-1]+pix/2,y[0]-pix/2,y[-1]+pix/2),origin='lower',vmin=0,vmax=1,interpolation='nearest')
 prep(ax,lim);return x,y,m
def title(ax,s):ax.set_title(s,color='white',fontsize=12,pad=8)
lim=(96,140,32,69)
ax=fig.add_subplot(grid[0,:2]);section(ax,q,.90013,lim,.06,new);title(ax,'Actual source-local two-key top-row coupon at Z0.9')
ax.add_patch(plt.Rectangle((114.8,54.8),4.6,4.6,fill=False,ec=rem,lw=2))
ax.annotate('Native rounded elbow',(117.8,57.6),(105,64),color=rem,fontsize=12,arrowprops={'arrowstyle':'->','color':rem})
ax.text(98,33.5,'19 mm source pitch; two staggered V9a keys',fontsize=9,color=bg,fontweight='bold')
ax=fig.add_subplot(grid[0,2]);L=(115,119.5,54.8,59.3);x,y,m=section(ax,b,.90013,L,.0125,old);n=mask_at(q,.90013,x,y);ax.contour(x,y,n,levels=[.5],colors=[new],linewidths=1.8)
delta=m&~n;ax.imshow(np.ma.masked_where(~delta,delta),cmap=ListedColormap([rem,rem]),extent=(x[0]-.00625,x[-1]+.00625,y[0]-.00625,y[-1]+.00625),origin='lower',interpolation='nearest')
title(ax,'Actual material-only relief\nold gray • new cyan outline')
for i,z in enumerate([.90013,1.50013,1.85013]):
 ax=fig.add_subplot(grid[1,i]);x,y,m=section(ax,q,z,L,.0125,new);om=mask_at(b,z,x,y)
 ax.contour(x,y,om,levels=[.5],colors=[old],linestyles='--',linewidths=1.3)
 ax.imshow(np.ma.masked_where(~(om&~m),om&~m),cmap=ListedColormap([rem,rem]),extent=(x[0]-.00625,x[-1]+.00625,y[0]-.00625,y[-1]+.00625),origin='lower',interpolation='nearest')
 title(ax,f'Actual layer Z{z:.2f} mm\n'+('R1 tangent arc' if i==0 else 'Controlled taper' if i==1 else 'Original roof unchanged'))
 ax.set_xlabel('X (mm)',color='#bcd2df');ax.set_ylabel('Y (mm)',color='#bcd2df')
fig.suptitle('REGULAR ROW • Source-native internal corner finishing',fontsize=20,fontweight='bold',color='white',y=.98)
fig.text(.5,.035,'Original Ø2 passage and protected V9a geometry unchanged • added void only • actual raw STL sections • physical print not verified',color='#c6dbe4',ha='center',fontsize=11)
fig.subplots_adjust(top=.90,bottom=.11,left=.07,right=.96)
fig.savefig(P/'native-row-corner-R1-proof.png',dpi=160,facecolor=fig.get_facecolor())
