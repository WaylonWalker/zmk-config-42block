import sys
from pathlib import Path
R=Path(__file__).resolve().parent;D=R/'out-capture-gap-v2'; S=R.parent
sys.path.insert(0,str(S/'macro15'));from support_screen import *
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
y=-71.9+.00017; xs=np.arange(-54,-18,.035);zs=np.arange(-3,17,.035)
paths=[D/'sled-M4-reinforced-case-crop.stl',D/'sled-main-native-direct.stl',D/'male-housing.stl',D/'female-housing.stl',D/'male-metal.stl',D/'female-metal.stl',S/'macro15/power-harness/reference13/ref13-macro-pcb.stl']
fig,axs=plt.subplots(2,1,figsize=(11,10),facecolor='#14212d')
cmap=ListedColormap(['#14212d','#839ca9','#4dadc0','#292b31','#44444c','#f4bd52','#e19436','#3b885a'])
for ax,shift in zip(axs,[0,-5]):
 out=np.zeros((len(zs),len(xs)),int)
 for i,p in enumerate(paths,1):
  t=load(p)
  if i in [3,5,7]:t[:,:,2]+=shift
  m=mask_at(t[:,:,[0,2,1]],y,xs,zs);out[m]=i
 ax.imshow(out,extent=[xs[0],xs[-1],zs[0],zs[-1]],origin='lower',aspect='equal',interpolation='nearest',cmap=cmap,vmin=0,vmax=7)
 ax.set_title('Mated native connector cross section' if shift==0 else 'PCB and both male strips unplug together (5 mm down)',color='white',fontweight='bold',fontsize=15)
 ax.tick_params(colors='white')
 if shift==0:
  for label,xy,tx in [('Fixed female strip in C rail',(-43.62,9),(-53,15)),('Solder tail stays with fixed sled',(-28.38,12),(-35,15)),('Removable PCB, USB datum unchanged',(-36,3.4),(-42,-2))]:
   ax.annotate(label,xy=xy,xytext=tx,color='white', fontsize=10,arrowprops={'arrowstyle':'->','color':'white'},bbox={'fc':'#14212d','alpha':.95})
fig.text(.06,.03,'Actual native BRep mesh section. Gold = contact and solder tail; teal = retaining frame; green = PCB.\nDimensions are provisional pending actual strip measurement and physical fit. No electrical/contact certification.',color='white',fontsize=10)
fig.tight_layout(rect=[0,.08,1,.98]);fig.savefig(D/'actual-native-mated-unplugged-section.png',dpi=140,facecolor=fig.get_facecolor())
