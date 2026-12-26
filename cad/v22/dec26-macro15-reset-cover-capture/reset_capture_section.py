from support_screen import *
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
D=Path('mechanical-assembly-review/internal-m4-native-candidate')
case=load(Path('narrow-merged/reset-harness-successor/case-RAW-REVIEW.stl'));cover=load(D/'reset-cover-positive-capture.stl');holder=load(D/'reset-indexing-ear-screwless-holder.stl');stem=load(D/'reset-stem-representative-REVIEW.stl')
xs=np.arange(-18,3,.045);zs=np.arange(-3,12,.045);y=-80.5+.00013
v=np.zeros((len(zs),len(xs)),int)
for i,t in enumerate([case,cover,holder,stem],1):
 m=mask_at(t[:,:,[0,2,1]],y,xs,zs);v[m]=i
fig,ax=plt.subplots(figsize=(10,7),facecolor='#14212d')
ax.imshow(v,extent=[xs[0],xs[-1],zs[0],zs[-1]],origin='lower',aspect='equal',interpolation='nearest',cmap=ListedColormap(['#1a2b38','#90b6c2','#e8a668','#6e8eb9','#ecd263']),vmin=0,vmax=4)
ax.annotate('Original indexing ear\nno extra screw',xy=(-12.5,1.1),xytext=(-17,6),color='white',fontsize=12,arrowprops={'arrowstyle':'->','color':'white'})
ax.annotate('Capture lip under actual flange\nexisting 4 cover screws hold it positively',xy=(-8.5,-.1),xytext=(-17,-2.3),color='white',fontsize=11,arrowprops={'arrowstyle':'->','color':'#f1b47c'},bbox=dict(boxstyle='round,pad=.2',fc='#14212d'))
ax.annotate('Ø5 reset tool opening\nbutton envelope below surface',xy=(-5,-1.3),xytext=(-2.5,-2.5),color='white',fontsize=11,arrowprops={'arrowstyle':'->','color':'#f3d66d'})
ax.annotate('Original native case\npositive upper stop',xy=(-5,8.2),xytext=(-2.5,10),color='white',fontsize=11,arrowprops={'arrowstyle':'->','color':'white'})
ax.set_title('Actual native reset-cover capture section',color='white',fontsize=19,fontweight='bold');ax.set(xlabel='X (mm)',ylabel='Z (mm)',xlim=(-18,3),ylim=(-3,12));ax.tick_params(colors='white');ax.xaxis.label.set_color('white');ax.yaxis.label.set_color('white');fig.text(.07,.025,'Blue locator = original exterior geometry, ear screw void filled only. Orange cover = new native retaining annulus.\nActual rigid geometry prevents axial movement; purchased button and physical fit require a small print test.',color='white',fontsize=10)
fig.tight_layout(rect=[0,.09,1,.98]);fig.savefig(D/'reset-cover-capture-actual-section.png',dpi=145,facecolor=fig.get_facecolor())
