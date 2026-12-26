"""Visual actual generated native plates and flush door, no generic CAD mockup.
Underside is native BRep triangulation for display only; opening section exact
native BRep/plane curves, measured intersections documented independently.
"""
from service_aperture import *
from OCP.BRepAlgoAPI import BRepAlgoAPI_Section
from OCP.gp import gp_Pln,gp_Pnt,gp_Dir
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np
from pathlib import Path
prior=[load('../broad-plate-service-v2/out/plate-%s-M4-service.step'%i) for i in range(2)];new=[load('out/plate-%s-M4-service.step'%i) for i in range(2)];droot=Path('../center-battery-m4-successor/out-flush-door');dw=load(droot/'door-flush-world.step');dl=load(droot/'door-flush-local.step');screw=load(droot/'door-flush-screw-world.step')
def draw(ax,s,col):
 vs,fs=s.tessellate(.55,.22);v=np.array([[p.x,p.y,p.z] for p in vs]);t=v[np.array(fs)];a=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);n=np.divide(a,np.linalg.norm(a,axis=1)[:,None],out=np.zeros_like(a),where=np.linalg.norm(a,axis=1)[:,None]>1e-9);light=np.array([-.2,-.4,-.88]);shade=.65+.35*np.clip(n@light,0,1);base=np.array(col);colors=np.clip(shade[:,None]*base,0,1);ax.add_collection3d(Poly3DCollection(t,facecolors=colors,edgecolors='none'))
fig=plt.figure(figsize=(14,8.6),facecolor='#f4f3ef');fig.suptitle('PORTA JOHN / Actual source-native compact underside',fontsize=23,fontweight='bold',color='#1b2932')
for idx,ps in enumerate([prior,new],1):
 ax=fig.add_subplot(1,2,idx,projection='3d');ax.set_facecolor('#f4f3ef');draw(ax,ps[0],(.50,.61,.67));draw(ax,ps[1],(.36,.48,.55))
 if idx in (1,2):draw(ax,dw,(.79,.57,.32));draw(ax,screw,(.72,.73,.75))
 ax.set_xlim(-180,180);ax.set_ylim(-108,77);ax.set_zlim(-4,6);ax.set_box_aspect((360,185,10));ax.set_proj_type('ortho');ax.view_init(-70,-90);ax.axis('off');ax.set_title('Original 42 • 360mm' if idx==1 else 'Compact 36 candidate • 289mm',fontsize=14,fontweight='bold',color='#344e60',pad=15)
fig.text(.5,.045,'71mm narrower stock; five M4 bosses retained, compact rear moved to ±136.5,63. Same twelve clips and separate flush battery door.',ha='center',fontsize=10,color='#344e60');fig.tight_layout(rect=(0,.07,1,.93));fig.savefig('porta-john-compact-actual-underside.png',dpi=180,bbox_inches='tight',facecolor=fig.get_facecolor())
