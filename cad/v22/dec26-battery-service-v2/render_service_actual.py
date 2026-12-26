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
prior=[load('../broad-plate-m4/out/plate-%s-M4.step'%i) for i in range(2)];new=[load('out/plate-%s-M4-service.step'%i) for i in range(2)];droot=Path('../center-battery-m4-successor/out-flush-door');dw=load(droot/'door-flush-world.step');dl=load(droot/'door-flush-local.step');screw=load(droot/'door-flush-screw-world.step')
def draw(ax,s,col):
 vs,fs=s.tessellate(.55,.22);v=np.array([[p.x,p.y,p.z] for p in vs]);t=v[np.array(fs)];a=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);n=np.divide(a,np.linalg.norm(a,axis=1)[:,None],out=np.zeros_like(a),where=np.linalg.norm(a,axis=1)[:,None]>1e-9);light=np.array([-.2,-.4,-.88]);shade=.65+.35*np.clip(n@light,0,1);base=np.array(col);colors=np.clip(shade[:,None]*base,0,1);ax.add_collection3d(Poly3DCollection(t,facecolors=colors,edgecolors='none'))
fig=plt.figure(figsize=(14,8.6),facecolor='#f4f3ef');fig.suptitle('PORTA JOHN / Actual native underside before & after',fontsize=23,fontweight='bold',color='#1b2932')
for idx,ps in enumerate([prior,new],1):
 ax=fig.add_subplot(1,2,idx,projection='3d');ax.set_facecolor('#f4f3ef');draw(ax,ps[0],(.50,.61,.67));draw(ax,ps[1],(.36,.48,.55))
 if idx==2:draw(ax,dw,(.79,.57,.32));draw(ax,screw,(.72,.73,.75))
 ax.set_xlim(-180,180);ax.set_ylim(-108,77);ax.set_zlim(-4,6);ax.set_box_aspect((360,185,10));ax.set_proj_type('ortho');ax.view_init(-70,-90);ax.axis('off');ax.set_title('Prior M4 broad plate • no access' if idx==1 else 'Service v2 • separate flush 2mm battery door',fontsize=14,fontweight='bold',color='#344e60',pad=15)
fig.text(.5,.045,'Same source-native outer plate, five M4 locating bosses and twelve clip recesses; paired clip/split joint moves 3mm to preserve clearance. Gold = actual native flush door.',ha='center',fontsize=10,color='#344e60');fig.tight_layout(rect=(0,.07,1,.93));fig.savefig('porta-john-service-actual-underside.png',dpi=180,bbox_inches='tight',facecolor=fig.get_facecolor())
# Exact native section through actual door hinge/screw plane in world x-z.
fig,axs=plt.subplots(2,1,figsize=(13,7),facecolor='#f4f3ef');fig.suptitle('PORTA JOHN / Actual flush door opening clearance',fontsize=23,fontweight='bold',color='#1b2932');plane=gp_Pln(gp_Pnt(0,25,0),gp_Dir(0,1,0));
def draw_section(ax,s,col,lw=2):
 op=BRepAlgoAPI_Section(s.wrapped,plane);op.Build();sh=cq.Shape.cast(op.Shape())
 for e in sh.Edges():
  ps=e.sample(max(2,int(e.Length()/.25)+1))[0];ax.plot([p.x for p in ps],[p.z for p in ps],color=col,linewidth=lw)
for i,(ax,d) in enumerate(zip(axs,[dw,pose(dl,-10,0,0)])):
 ax.set_facecolor('#f4f3ef');draw_section(ax,new[0],'#344e60');draw_section(ax,new[1],'#344e60');draw_section(ax,d,'#b57538');ax.axhline(-3,color='#8ba4b0',ls='--',linewidth=.65);ax.set_xlim(-48,52);ax.set_ylim(-16,7);ax.set_aspect('equal');ax.grid(alpha=.15);ax.set_ylabel('World Z (mm)');ax.set_title('Closed, panel flush at Z −3' if i==0 else 'Opening/latch release, −10° pose (prior worst contact) now no overlap',fontsize=13,fontweight='bold',color='#344e60');
 axs[-1].set_xlabel('World X (mm) at Y=25mm')
fig.text(.5,.025,'45 sampled actual native door opening/closing poses: worst Boolean overlap 0.000 mm³. Static screw/driver and door overlap 0.000 mm³. Physical/slicer validation still required.',ha='center',fontsize=10,color='#344e60');fig.tight_layout(rect=(0,.06,1,.92));fig.savefig('porta-john-service-actual-opening.png',dpi=180,bbox_inches='tight',facecolor=fig.get_facecolor())
