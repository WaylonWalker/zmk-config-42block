"""First material above bottom-open actual source-native cavities. Not slicer."""
from support_screen import *
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path('narrow-merged/row-mouth-full-successor');T=load(R/'case-RAW-REVIEW.stl');xs=np.arange(-56.875,44,.35);ys=np.arange(-90.875,-20,.35)
roof=np.full((len(ys),len(xs)),np.nan);spans=[]
for z in np.arange(.10013,17.9,.2):
    m=mask_at(T,z,xs,ys);roof[np.isnan(roof)&m]=z
print('roof samples',flush=True)
np.savez('roof-support-map.npz',x=xs,y=ys,z=roof)
for x,y in [(-36,-82),(-36,-76),(-36,-68),(-36,-60),(-36,-54),(-36,-44),(-36,-34),(12,-53.5),(-6,-53.5),(30,-53.5),(12,-44),(12,-60)]:
 i,j=np.abs(ys-y).argmin(),np.abs(xs-x).argmin();print(x,y,roof[i,j],flush=True)
fig,ax=plt.subplots(figsize=(12,8));im=ax.imshow(roof,extent=[xs[0],xs[-1],ys[0],ys[-1]],origin='lower',vmin=0,vmax=16,cmap='turbo');fig.colorbar(im,label='First solid Z above underside (mm)');ax.set_title('Actual Macro15 bottom-open roof height map');ax.set_xlabel('X');ax.set_ylabel('Y');fig.savefig('roof-support-map.png',dpi=130)
