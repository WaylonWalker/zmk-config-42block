"""Actual source-native stock/merged/well geometry comparison for side walls.
Does not claim hardware/complete key population. Native own v1 previous 3-key
proof supplies before left section, v2 narrow stock actual cutter slice after.
"""
from narrow_merged import *
from support_screen import load,mask_at
import numpy as np,matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
p=Narrow();out=Path('narrow-merged');out.mkdir(exist_ok=True)
body=blank(p);w=rounded(98,60,3,10.1,8.9,0,11);t,_=narrow_shared(p)
body=valid(cut(body,w,t),'actual native narrow stock with row/column trunks and keywell')
body.exportStl(str(out/'narrow-envelope-wall-proof.stl'),.025,.1);cq.exporters.export(body,str(out/'narrow-envelope-wall-proof.step'))
fig,axs=plt.subplots(2,1,figsize=(11,6.8),facecolor='#f8fafc',layout='constrained')
cmap=plt.matplotlib.colors.ListedColormap(['#f7f9fb','#526f87'])
def slice_mesh(path,ax,lo,hi,y,lab):
 tr=load(path)[:,:,[0,2,1]];xs=np.arange(lo,hi,.05);zs=np.arange(0,18,.05)
 m=mask_at(tr,y,xs,zs);ax.imshow(m,origin='lower',extent=[xs[0],xs[-1],zs[0],zs[-1]],aspect='equal',cmap=cmap,interpolation='nearest');ax.set_title(lab,loc='left',fontweight='bold',color='#18384f');ax.set(xlabel='X (mm)',ylabel='Z (mm)');ax.grid(alpha=.12)
# Older actual left side proof only: compare same section Y=25.
old=Path('merged-trunk-v1/merged-three-key-native-proof-RAW-REVIEW.stl')
slice_mesh(old,axs[0],-67,-38,25.00013,'BEFORE: 134mm case, left row trunk / cap well wall')
axs[0].annotate('0.05mm wall — not acceptable',xy=(-49.025,12),xytext=(-59,16),fontsize=10,color='#a94628',fontweight='bold',arrowprops=dict(arrowstyle='->',color='#a94628'),bbox=dict(facecolor='white',edgecolor='none'))
slice_mesh(out/'narrow-envelope-wall-proof.stl',axs[1],-59,-38,25.00013,'AFTER: 116mm asymmetric case, native actual outer stock/well/trunk')
axs[1].annotate('1.5mm solid ligament',xy=(-49.75,12.5),xytext=(-58,17),fontsize=10,color='#17634d',fontweight='bold',arrowprops=dict(arrowstyle='->',color='#17634d'),bbox=dict(facecolor='white',edgecolor='none'))
axs[1].annotate('4mm outer side web',xy=(-57,8),xytext=(-57.5,3),fontsize=10,color='#17634d',fontweight='bold',arrowprops=dict(arrowstyle='->',color='#17634d'),bbox=dict(facecolor='white',edgecolor='none'))
fig.suptitle('Macro15 • actual native wall correction',fontsize=19,fontweight='bold',color='#18384f')
fig.savefig('visual/narrow-merged-wall-before-after.png',dpi=170)
