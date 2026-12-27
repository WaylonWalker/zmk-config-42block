from pathlib import Path
import numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import struct
def mesh(f):
 with open(f,'rb') as p:p.seek(80);n=struct.unpack('<I',p.read(4))[0]
 dt=np.dtype([('normal','<f4',(3,)),('pts','<f4',(3,3)),('attr','<u2')]);return np.memmap(f,dtype=dt,mode='r',offset=84,shape=(n,))['pts'].astype(float)
fig=plt.figure(figsize=(11,6.7),facecolor='#eef2f4',dpi=160)
fig.text(.06,.94,'Macro9  |  R60 curved front lip',fontsize=23,weight='bold',color='#152a35')
fig.text(.06,.89,'Actual native stock only · 92 × 84 mm · unchanged ortholinear well · no thumb cluster',fontsize=11,color='#476171')
for i,(fn,name) in enumerate([('Macro9-baseline-stock','Before — flat stock'),('Macro9-curved-stock','After — R60 front lip')]):
 v=mesh(Path('out')/(fn+'.stl'))
 ax=fig.add_subplot(1,2,i+1,projection='3d')
 ax.set_position([.035+i*.485,.30,.465,.53])
 u=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);u/=np.linalg.norm(u,axis=1)[:,None]
 cam=np.array([np.cos(np.radians(30))*np.cos(np.radians(-80)),np.cos(np.radians(30))*np.sin(np.radians(-80)),np.sin(np.radians(30))]);mask=u@cam>1e-6;v=v[mask];u=u[mask]
 light=np.clip(.35+.50*(u @ np.array([-.25,-.45,.85])),.25,.95)
 base=np.array([.28,.62,.67]) if i else np.array([.46,.54,.61])
 color=np.clip(base[None,:]*light[:,None]*1.25,0,1)
 pc=Poly3DCollection(v,facecolors=color,edgecolors='none',antialiased=False);ax.add_collection3d(pc)
 ax.set(xlim=(-46,46),ylim=(-42,42),zlim=(0,18));ax.patch.set_alpha(0);ax.set_box_aspect((92,84,18));ax.view_init(elev=30,azim=-80);ax.axis('off')
 fig.text(.07+i*.485,.29,name,fontsize=14,weight='bold',color='#183543')
# Profile actual tessellated edge samples at front wall; plotted along all vertex Ys from visible top facets (X near full-width core).
a=fig.add_axes([.10,.12,.80,.13]);a.set_facecolor('#eef2f4')
for fn,c,label in [('Macro9-baseline-stock','#526e8a','flat'),('Macro9-curved-stock','#1d8b90','curved')]:
 v=mesh(Path('out')/(fn+'.stl')).reshape(-1,3);v=v[(v[:,1]<-30.9)&(v[:,2]>15)]
 ys=np.unique(v[:,1]);zz=np.array([np.max(v[v[:,1]==y,2]) for y in ys]);a.plot(ys,zz,'o-',markersize=2,label=label,color=c,lw=2)
a.set_xlim(-42.2,-30.8);a.set_ylim(16.8,18.1);a.set_xlabel('Front strip Y (mm) — actual mesh vertex top profile, vertically magnified',fontsize=9);a.set_ylabel('Print Z (mm)',fontsize=9);a.legend(loc='lower right',fontsize=8,frameon=False);a.spines[['right','top']].set_visible(False);a.grid(alpha=.15)
fig.text(.06,.015,'Partial native run: raw topology clean for both blanks. Guard/volume QA and Macro15 were interrupted. No assembly or print release.',fontsize=8.2,color='#a4502f')
fig.savefig('Macro9-actual-native-stock-partial.png',facecolor=fig.get_facecolor(),dpi=160)
