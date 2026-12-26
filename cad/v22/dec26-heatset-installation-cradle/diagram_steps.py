"""Native CAD-derived instructional figure. The brass envelope/tool are schematic."""
import os,sys,math
from pathlib import Path
import cadquery as cq
from cadquery import Vector as V
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from mpl_toolkits.mplot3d import proj3d
from matplotlib.patches import Rectangle
from matplotlib.colors import to_rgb
from dataclasses import replace
B=Path(sys.argv[1]);O=Path(sys.argv[2])
sys.path.insert(0,str(B/'source-repo/cad/v22/dec26-determinate-alignment-coupon'))
from determinate import P,hardware
p=replace(P(),insert_len=6,insert_od=6.01)
side=cq.importers.importStep(str(B/'proof/TMK-9006-R04-compact.step')).val()
center=cq.importers.importStep(str(B/'proof/TMK-9005-R02-compact.step')).val()
jig=cq.importers.importStep(str(O/'TMK-J01-R01-insert-cradle.step')).val()
corner=V(12,9,23);pl=cq.Plane(corner,p.u,-p.n)
q=pl.toLocalCoords(side).translate((0,0,3));seat=pl.toLocalCoords(p.s+p.n*p.grip)+V(0,0,3)
blue='#447ab0';amber='#efc552';gold='#c48b22';ink='#20364d';red='#ce4634';muted='#53677d';bg='#f0f4f8'
fig=plt.figure(figsize=(8.5,15),facecolor=bg)
fig.text(.055,.972,'Install the insert square',fontsize=26,fontweight='bold',color=ink)
fig.text(.055,.948,'TMK-J01 R01  •  TMK-9006 R04 / 9005 R02',fontsize=13,color=muted)
def mesh(ax,items):
  polys=[];colors=[]
  for obj,col in items:
    vs,ts=obj.tessellate(.08,.16);v=np.array([a.toTuple() for a in vs]);poly=v[np.array(ts)]
    n=np.cross(poly[:,1]-poly[:,0],poly[:,2]-poly[:,0]);n/=np.maximum(1e-12,np.linalg.norm(n,axis=1))[:,None]
    shade=.67+.33*np.abs(n@np.array([.42,-.47,.775]))
    polys.extend(poly);colors.extend(np.clip(np.array(to_rgb(col))*shade[:,None],0,1))
  ax.add_collection3d(Poly3DCollection(polys,facecolors=colors,edgecolors='none'))
def ax3d(y,items,lim,elev=32,az=-65):
 ax=fig.add_axes([.005,y,.61,.198],projection='3d')
 mesh(ax,items)
 ax.set(xlim=lim[0],ylim=lim[1],zlim=lim[2])
 ax.set_box_aspect([hi-lo for lo,hi in lim]);ax.view_init(elev=elev,azim=az);ax.set_axis_off();ax.set_facecolor(bg)
 return ax
def words(y,n,title,body):
 fig.text(.59,y+.184,f'{n:02d}',fontweight='bold',fontsize=19,color=red)
 fig.text(.59,y+.158,title,color=ink,fontsize=17,fontweight='bold',va='top')
 fig.text(.59,y+.106,body,color=muted,fontsize=12.5,va='top',linespacing=1.5)
def arrow(ax,pa,pb,label=None):
 x0,y0,z0=pa;x1,y1,z1=pb
 ax.quiver(x0,y0,z0,x1-x0,y1-y0,z1-z0,color=red,linewidth=2.5,arrow_length_ratio=.20)
 if label: ax.text(x0,y0,z0,label,color=red,fontsize=10,fontweight='bold')
# 1: R04 intentionally above socket, not a fake shape
ax=ax3d(.742,[(jig,blue),(q.translate((0,0,9)),amber)],[(-18,18),(-24,15),(0,42)])
arrow(ax,(11,-10,31),(11,-10,20))
words(.742,1,'Drop R04 in','Insert hole faces up.\nThree exterior faces\nrest in the blue nest.\nCold-fit: no rocking,\nno forcing.')
# 2: schematic brass cylinder ring, not unverified tool geometry
brass=cq.Solid.makeCylinder(3.005,6,V(seat.x,seat.y,seat.z+5)).cut(cq.Solid.makeCylinder(1.7,6.2,V(seat.x,seat.y,seat.z+4.9)))
ax=ax3d(.52,[(jig,blue),(q,amber),(brass,gold)],[(-18,18),(-24,15),(0,48)],36,-55)
arrow(ax,(seat.x,seat.y,seat.z+18),(seat.x,seat.y,seat.z+11))
words(.52,2,'Heat-set vertically','Illustrative brass\nM4 × 6 mm insert.\nTool follows the bore\naxis, not the ramp.\nKeep hot tip clear\nof the blue cradle.')
# 3: exact section plane containing bore and steepest ramp direction.
# In local frame outward ramp normal has 14.1° lean in its horizontal projection.
N=pl.toLocalCoords(corner+V(-1,0,-1).normalized())-pl.toLocalCoords(corner)
h=V(N.x,N.y,0).normalized()
def xyz(s,z):return seat+h*s+V(0,0,z)
w=cq.Wire.makePolygon([xyz(s,z)for s,z in [(-30,-30),(30,-30),(30,30),(-30,30),(-30,-30)]])
sec=q.intersect(cq.Face.makeFromWires(w))
ax=fig.add_axes([.06,.302,.49,.194]);ax.set_facecolor('#ffffff')
def xy(v):
 dv=v-seat;return (dv.dot(h),dv.z)
poly=[]
for f in sec.Faces():
 v,t=f.tessellate(.01,.05);pts=np.array([xy(a)for a in v]);poly.extend(pts[t])
ax.add_collection(PolyCollection(poly,facecolors=amber,edgecolors='none'))
for f in sec.Faces():
 for e in f.Edges():
  try: ps,_=e.sample(40);po=np.array([xy(a) for a in ps]);ax.plot(po[:,0],po[:,1],c='#997522',lw=.6)
  except Exception: pass
# conservative envelope is illustrative, pilot intentionally has interference for melt
for s in [-3.005,1.7]:
 ax.add_patch(Rectangle((s,-6),1.305,6,facecolor=gold,edgecolor='#8d6219',alpha=.84))
ax.axhline(0,color=red,ls='--',lw=1.4);ax.axvline(0,color='#3475a5',ls=':',lw=1.5)
ax.annotate('',xy=(0,0.9),xytext=(0,4.8),arrowprops=dict(arrowstyle='-|>',color=red,lw=2))
ax.annotate('Target plane',xy=(3.2,0),xytext=(4.2,-2),fontsize=10,color=red,arrowprops=dict(arrowstyle='-',color=red))
ax.text(-7.8,4.8,'14.1° ramp tilt',fontsize=10,color=ink)
ax.set(xlim=(-8.2,8.2),ylim=(-8.1,6.2));ax.set_aspect('equal');ax.set_xticks([]);ax.set_yticks([])
for s in ax.spines.values():s.set_visible(False)
words(.295,3,'Seat at the bore','Cross-section from\nactual R04 CAD.\nTarget is the pilot\ntransition, NOT the\nsloped outer face.\nNever force deeper.')
# 4: native assembly original coordinate system, bottom-facing side, screw solid schematic hardware as authored.
# Show screw part inserted in original CAD pose, use lower viewing angle for underside.
screw=hardware(p)[5]
ax=ax3d(.073,[(center,'#d5a43b'),(side,'#f2d67b'),(screw,'#475564')],[(-24,14),(-10,10),(-7,24)],-32,-118)
# red line marks access direction; native screw head is in bottom access bore.
head=p.s-p.n*4
arrow(ax,(head.x-p.n.x*8,head.y-p.n.y*8,head.z-p.n.z*8),(head.x-p.n.x*1,head.y-p.n.y*1,head.z-p.n.z*1))
fig.canvas.draw()
xh,yh,zh=proj3d.proj_transform(head.x,head.y,head.z,ax.get_proj())
ax.annotate('M4 × 8',xy=(xh,yh),xycoords='data',xytext=(.13,.12),textcoords='axes fraction',color=red,fontsize=11,fontweight='bold',arrowprops=dict(arrowstyle='-|>',color=red,lw=2))
words(.073,4,'Cool, then join','Remove the cooled\nR04. Register R02,\nhand-start M4 × 8\nfrom bottom. Gently\ntighten; check seam\nand step both ends.')
for y in [.735,.513,.290]:
 fig.add_artist(plt.Line2D([.055,.945],[y,y],transform=fig.transFigure,color='#c4d0de',lw=.9))
fig.text(.055,.030,'Native CAD geometry • brass silhouette is illustrative • not a hot-tool depth stop',fontsize=10,color=muted)
fig.text(.055,.014,'No physical fixture test yet. Stop if the insert binds, the part melts or the screw will not hand-start.',fontsize=9,color=muted)
fig.savefig(O/'TMK-J01-four-step-guide.png',dpi=200,facecolor=bg)
