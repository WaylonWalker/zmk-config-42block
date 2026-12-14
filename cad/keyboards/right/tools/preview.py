import trimesh,numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from pathlib import Path
R=Path(__file__).resolve().parents[1]
m=trimesh.load(R/'reference-preview/right-seats-review.stl',force='mesh')
fig,axs=plt.subplots(1,2,figsize=(15,8.5),facecolor='#f5f7fa')
for ax,eye,title in zip(axs,[(.8,-1,1.5),(.8,-1,-1.5)],['Top / switch wells','Underside / socket seats']):
 eye=np.array(eye);eye/=np.linalg.norm(eye);u=np.cross([0,0,1],eye);u/=np.linalg.norm(u);v=np.cross(eye,u)
 tri=m.triangles;depth=tri.mean(1)@eye;order=np.argsort(depth);normal=m.face_normals
 # draw back to front, no outlines, shaded actual mesh
 light=np.array([.25,-.5,1 if eye[2]>0 else -1]);light/=np.linalg.norm(light)
 intensity=.55+.45*np.maximum(normal@light,0);color=np.array([.54,.70,.82])*intensity[:,None]
 xy=np.stack([tri@u,tri@v],axis=-1)
 ax.add_collection(PolyCollection(xy[order],facecolors=color[order],edgecolors='none',rasterized=True));ax.autoscale_view();ax.set_aspect('equal');ax.axis('off');ax.set_title(title,fontsize=16,pad=18)
fig.suptitle('PORTA JOHN v10  /  RIGHT HOUSING + 21 MX SEATS',fontsize=22,weight='bold',y=.97)
fig.text(.5,.035,'Independent STEP-cutter construction • review tessellation only • electronics pockets and trace cuts not yet integrated',ha='center',fontsize=12,color='#475569')
fig.tight_layout(rect=[0,.06,1,.92]);fig.savefig(R/'generated/right-housing-review.png',dpi=170);plt.close(fig)
