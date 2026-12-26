"""Actual native BRep sections, source guard shapes and motion keepout."""
from pathlib import Path
import sys,json
import cadquery as cq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.collections import LineCollection
D=Path(sys.argv[1]) if len(sys.argv)>1 else Path('native')
def ld(n):return cq.importers.importStep(str(D/(n+'.step'))).val()
def section(ax,s,plane,datum,col,lw=1.2,alpha=1,ls='-'):
 if plane=='XZ':origin=(0,datum,0);coord=(0,2)
 elif plane=='XY':origin=(0,0,datum);coord=(0,1)
 elif plane=='YZ':origin=(datum,0,0);coord=(1,2)
 else:raise ValueError(plane)
 sec=cq.Workplane(plane,origin=origin).newObject([s]).section().val()
 for e in sec.Edges():
  ps,_=e.sample(.025);pp=[(p.toTuple()[coord[0]],p.toTuple()[coord[1]])for p in ps]
  if pp:ax.plot(*zip(*pp),c=col,lw=lw,alpha=alpha,ls=ls)
case=ld('new-service-crop');keep=ld('withdrawal');pcb=ld('pcb');main=ld('main');female=ld('female-metal')
neg=ld('battery-negative-direct-final-guard');pos=ld('switch-positive-return-final-guard');rst=ld('reset-RST-final-guard');gnd=ld('reset-GND-final-guard')
fig,axs=plt.subplots(1,2,figsize=(13,6),facecolor='#142631')
for ax in axs:ax.set_facecolor('#203744')
for ax,y,name in zip(axs,(-70.63,-83.0),('Battery − : crosses above the board','Switched + : remains beside the board')):
 for s,c,w,alpha in [(case,'#8298a1',.8,.7),(keep,'#6ec6c7',1.6,1),(pcb.translate((0,0,-2.5)),'#769df1',1.5,1),(main,'#b1a5cd',1.0,.7),(female,'#dfad60',.7,.7),(neg,'#7ae2a2',2.4,1),(pos,'#f4a667',2.4,1),(rst,'#dabdff',1.4,.9),(gnd,'#dabdff',1.4,.9)]:section(ax,s,'XZ',y,c,w,alpha)
 ax.set(xlim=(-53,-18),ylim=(-9.5,15),aspect='equal',xlabel='World X (mm)',ylabel='World Z (mm)',title=f'{name}\nNative section Y = {y:.2f} mm')
 ax.grid(alpha=.2);ax.tick_params(colors='#bdd1dc');ax.xaxis.label.set_color('#d9e6ef');ax.yaxis.label.set_color('#d9e6ef');ax.title.set_color('white')
 for sp in ax.spines.values():sp.set_color('#648192')
 ax.annotate('Withdrawal\n−10 mm',(-36,-7),(-36,-3.9),color='#6ec6c7',ha='center',arrowprops={'arrowstyle':'->','color':'#6ec6c7'})
axs[0].annotate('Fixed wire at Z12',(-36,12),(-43,14),color='#7ae2a2',arrowprops={'arrowstyle':'->','color':'#7ae2a2'})
legend=[Line2D([],[],c=c,label=n,lw=2)for c,n in [('#8298a1','actual source case crop'),('#6ec6c7','continuous withdrawal keepout'),('#769df1','PCB at −2.5 mm'),('#b1a5cd','stationary sled'),('#dfad60','female metal tails'),('#7ae2a2','B− guard'),('#f4a667','switched B+ guard'),('#dabdff','unchanged reset guards')]]
fig.legend(handles=legend,ncol=4,loc='lower center',bbox_to_anchor=(.5,.062),frameon=False,labelcolor='white',fontsize=10)
fig.suptitle('MACRO15 • Stationary battery wires during removable controller withdrawal',color='white',fontsize=17,fontweight='bold',y=.97)
fig.text(.5,.019,'Actual native section contours • PCB and male strips travel downward; cover removed and USB unplugged • physical fit still pending',ha='center',color='#bed0dd',fontsize=10)
fig.subplots_adjust(top=.82,bottom=.24,wspace=.13,left=.06,right=.97)
fig.savefig(D/'native-controller-withdrawal-routes.png',dpi=160,facecolor=fig.get_facecolor())
