"""Actual raw mesh section and proof views. No CAD/mesh modification."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Circle
from PIL import Image
import sys
D=Path(sys.argv[1])
def tris(path):
 dt=np.dtype([('normal','<f4',(3,)),('v','<f4',(3,3)),('attr','<u2')])
 return np.fromfile(path,dtype=dt,offset=84)['v'].astype(float)
def lines(T,y):
 T=T[(T[:,:,1].min(1)<y)&(T[:,:,1].max(1)>y)]
 L=[]
 for t in T:
  pts=[]
  for a,b in zip(t,np.roll(t,-1,axis=0)):
   if (a[1]<y)!=(b[1]<y):
    p=a+(b-a)*(y-a[1])/(b[1]-a[1]);pts.append(p[[0,2]])
  if len(pts)==2:L.append(pts)
 return np.array(L)
fig=plt.figure(figsize=(13,10),facecolor='#17242e')
gs=fig.add_gridspec(3,2,height_ratios=[.72,1,1.38],hspace=.16,wspace=.15)
for i,w in enumerate(('1.2','1.5')):
 d=D/f'threaded-{w}mm'
 for j,view in enumerate(('front','bottom')):
  ax=fig.add_subplot(gs[j,i]);ax.imshow(Image.open(d/f'proof-{view}.ppm'));ax.axis('off')
  if j==1:
   for yy in (243,530):
    ax.annotate('solder window',(969,yy),(1110,yy),color='#f2c26a',fontsize=9,arrowprops={'arrowstyle':'->','color':'#f2c26a'})
  ax.set_title(f'{w} mm  |  '+('Flared thread mouth' if j==0 else 'Actual underside • two access windows'),color='white',fontsize=13,pad=0)
 ax=fig.add_subplot(gs[2,i]);ax.set_facecolor('#203544')
 T=tris(d/'threaded-1.stl')
 for y,color,alpha,label in [(4.50013,'#65d7df',1,'Across row crossing'),(-6.95987,'#d0a97a',.65,'Across solder access')]:
  ax.add_collection(LineCollection(lines(T,y),colors=color,linewidths=1.6,alpha=alpha,label=label))
 z=2.35+float(w)/2
 ax.add_patch(Circle((-11.2,z),.2555,color='#f2c26a',zorder=8))
 ax.add_patch(Circle((-11.2,z),.4,fill=False,ec='#f2c26a',ls='--',lw=1,zorder=8))
 ax.annotate('Ø0.511 Cu\nØ0.8 guard',(-11.2,z),(-14.5,4.65),color='#f2c26a',fontsize=10,arrowprops={'arrowstyle':'->','color':'#f2c26a'})
 ax.annotate('0.45 mm wall',(-11.2,2.125),(-14.5,1.45),color='white',fontsize=10,arrowprops={'arrowstyle':'->','color':'white'})
 ax.annotate('existing socket\nvoid / approach',(-9.35,z),(-8.7,4.52),color='#d0a97a',fontsize=10,ha='center',arrowprops={'arrowstyle':'->','color':'#d0a97a'})
 ax.annotate('open row channel',(-11.2,1.3),(-8.4,.5),color='white',fontsize=10,ha='center',arrowprops={'arrowstyle':'->','color':'white'})
 ax.set(xlim=(-15,-6.6),ylim=(-.15,5.2),aspect='equal',xlabel='X (mm)',ylabel='Z (mm)')
 ax.tick_params(colors='#d3e4ed');ax.xaxis.label.set_color('#d3e4ed');ax.yaxis.label.set_color('#d3e4ed');ax.legend(loc='upper center',bbox_to_anchor=(.5,-.12),fontsize=8,facecolor='#203544',labelcolor='white',frameon=False,ncol=2)
 for sp in ax.spines.values():sp.set_color('#78919e')
fig.suptitle('Threaded column • actual native two-key calibration',color='white',fontsize=19,fontweight='bold',y=.98)
fig.text(.5,.025,'45° enclosed straight tunnel • 19 mm pitch • protected V9a unchanged • physical solder tap not verified',ha='center',color='#d3e4ed',fontsize=12)
fig.subplots_adjust(top=.90,bottom=.13,left=.05,right=.95)
fig.savefig(D/'threaded-column-proof.png',dpi=160,facecolor=fig.get_facecolor())
