"""Actual raw native compact full case orthographic engineering visual.
Uses read-only source-native complete mesh vertices, no CAD geometry repair or
extra cuts. Housing parts separately colored. Not assembly or print release.
"""
from pathlib import Path
import numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
P=Path('full-population-postfast');C=Path('full-population-flat/center');files=[('left',P/'left/left-full-native-RAW.stl'),('center',C/'center-full-native-RAW.stl'),('right',P/'right/right-full-native-RAW.stl')];colors={'left':np.array([.41,.58,.66]),'center':np.array([.73,.59,.40]),'right':np.array([.41,.58,.66])};shapes=[]
for h,p in files:
 b=p.read_bytes();tri=np.frombuffer(b,offset=84,dtype=[('n','<f4',(3,)),('p','<f4',(3,3)),('a','<u2')])['p'].astype(np.float32);d=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);n=np.divide(d,np.linalg.norm(d,axis=1)[:,None],out=np.zeros_like(d),where=np.linalg.norm(d,axis=1)[:,None]>1e-12);shapes.append((h,tri,n))
fig,axs=plt.subplots(1,2,figsize=(17,8.4),facecolor='#f4f3ef');fig.suptitle('PORTA JOHN / Compact 36 • actual native 289mm housing',fontsize=24,fontweight='bold',color='#1d2930',y=.96)
for ax,sg,title in zip(axs,[1,-1],['TOP / 36 native switch seats and rim','UNDERSIDE / 36 native lower sockets + shared route']):
 angle=np.deg2rad(18);c,s=np.cos(angle),np.sin(angle);view=np.array([0,-s,sg*c]);up=np.array([0,sg*c,s]);light=np.array([-.32,-.38,sg*.86]);p2=[];depth=[];col=[]
 for h,tri,n in shapes:
  good=n@view>1e-5;t=tri[good];ns=n[good];q=np.stack([t[:,:,0],t@up],axis=-1);z=(t@view).mean(axis=1);shade=.55+.4*np.clip(ns@light,0,1);col.append(np.clip(colors[h][None,:]*shade[:,None],0,1));p2.append(q);depth.append(z)
 p2=np.concatenate(p2);depth=np.concatenate(depth);col=np.concatenate(col);i=np.argsort(depth);ax.add_collection(PolyCollection(p2[i],facecolors=col[i],edgecolors='none',antialiased=False,rasterized=True));ax.autoscale();ax.set_aspect('equal');ax.axis('off');ax.set_title(title,fontsize=14,fontweight='bold',color='#344e60',pad=10)
fig.text(.5,.07,'Source native CAD • rigid 19mm pitch • 107mm shoulder datum • 289×185mm stock • all 36 switch cuts • 3 exact-manifold raw body meshes',ha='center',fontsize=12,color='#344e60',fontweight='semibold')
fig.text(.5,.038,'Engineering candidate: direct rear seam, complete row/column routing, controller/plate sockets, caps and physical print integration are separate pending gates.',ha='center',fontsize=11,color='#655f56')
fig.tight_layout(rect=(.015,.105,.985,.9));fig.savefig('porta-john-compact36-actual-native-top-underside.png',dpi=180,bbox_inches='tight',facecolor=fig.get_facecolor());print('actual source raw triangle records',[(h,len(t)) for h,t,n in shapes])
