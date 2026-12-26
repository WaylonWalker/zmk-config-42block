from pathlib import Path
import sys
R=Path(__file__).resolve().parent;D=R/'out-capture-gap-v2';P=R/'sled-print-support-v1';sys.path.insert(0,str(R.parent/'macro15'))
from support_screen import *
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
t=load(D/'sled-main-native-rear-down-PRINT-REVIEW.stl');s=[load(P/f'support-{i}.stl')for i in range(2)]
# X-Z plane at actual center of upper rail; no artificial geometry.
xs=np.arange(-54,-18,.045);zs=np.arange(-.3,44,.045);y=9.1+.00013
fig,ax=plt.subplots(figsize=(9,9),facecolor='#14212d')
m=np.zeros((len(zs),len(xs)),int)
for i,a in enumerate([t,*s],1):m[mask_at(a[:,:,[0,2,1]],y,xs,zs)]=min(i,2)
ax.imshow(m,extent=[xs[0],xs[-1],zs[0],zs[-1]],origin='lower',aspect='equal',interpolation='nearest',cmap=ListedColormap(['#14212d','#5eafc0','#e7a05b']),vmin=0,vmax=2)
ax.set_title('Actual native rear-down sled + two optional blocks',color='white',fontsize=15,fontweight='bold');ax.tick_params(colors='white')
ax.annotate('Optional native support blocks\n.20 mm gap at rail start',xy=(-43.6,10.9),xytext=(-52,2),color='white',fontsize=10,arrowprops={'arrowstyle':'->','color':'white'})
ax.annotate('Native female strip rail\nunchanged contact geometry',xy=(-42.2,24),xytext=(-52,32),color='white',fontsize=10,arrowprops={'arrowstyle':'->','color':'white'})
fig.text(.07,.035,'Actual native mesh section at y9.10. Orange supports withdraw outward before installing connectors.\nGeometric proof only; .2 mm breakaway coupon and real print required.',color='white',fontsize=10)
fig.tight_layout(rect=[0,.08,1,.97]);fig.savefig(P/'native-rear-down-support-section.png',dpi=140,facecolor=fig.get_facecolor())
