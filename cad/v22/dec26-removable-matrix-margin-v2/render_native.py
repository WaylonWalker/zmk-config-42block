"""Native route centerline plan, actual native BRep section overlay."""
from pathlib import Path
import sys,json,os
import cadquery as cq,numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.collections import LineCollection
from matplotlib.patches import Circle
R=Path(os.environ['MATRIX_PROOF_OUTPUT']).resolve();CAD=Path(os.environ['SOURCE_CHECKOUT']).resolve()/'cad/v22';A=R/'actual';D=Path(os.environ['WITHDRAWAL_OUTPUT']).resolve()/'native';COLD_OUTPUT=Path(os.environ['COLD_OUTPUT']).resolve()
sys.path.insert(0,str(CAD/'dec26-macro15-direct-ref13-matrix/source'))
from matrix_native_witness import native_path
names=['row-1','row-2','row-3','column-1','column-2','column-3','column-4','column-5']
colors=['#f4cc7b','#ff9a76','#ec8cbf','#61cee3','#82e6b3','#8aaefb','#bdb1ff','#afdb73']
def ld(p):return cq.importers.importStep(str(p)).val()
def sec(ax,s,plane,d,col,lw=.8,alpha=.7):
 origin=(0,d,0)if plane=='XZ'else(0,0,d);cc=(0,2)if plane=='XZ'else(0,1)
 q=cq.Workplane(plane,origin=origin).newObject([s]).section().val()
 for e in q.Edges():
  ps,_=e.sample(.08);pts=[(p.toTuple()[cc[0]],p.toTuple()[cc[1]])for p in ps]
  if pts:ax.plot(*zip(*pts),color=col,lw=lw,alpha=alpha)
def points(w):
 pp=[]
 for e in w.Edges():
  ps,_=e.sample(.1);pp+= [p.toTuple()for p in ps]
 return np.asarray(pp)
# Draw actual cold raw field section contour without importing entire case BRep.
def raw_section(ax,path,z,col):
 dt=np.dtype([('n','<f4',(3,)),('v','<f4',(3,3)),('attr','<u2')]);T=np.fromfile(path,dtype=dt,offset=84)['v'].astype(float);T=T[(T[:,:,2].min(1)<z)&(T[:,:,2].max(1)>z)]
 lines=[]
 for t in T:
  out=[]
  for a,b in zip(t,np.roll(t,-1,axis=0)):
   if (a[2]<z)!=(b[2]<z):out.append((a+(b-a)*(z-a[2])/(b[2]-a[2]))[:2])
  if len(out)==2:lines.append(out)
 ax.add_collection(LineCollection(lines,colors=col,linewidths=.5,alpha=.65))
fig=plt.figure(figsize=(15,10),facecolor='#14252f');gs=fig.add_gridspec(2,2,width_ratios=[1.1,1],height_ratios=[1.35,.8],hspace=.25,wspace=.14)
ax=fig.add_subplot(gs[:,0]);inset=fig.add_subplot(gs[0,1]);section=fig.add_subplot(gs[1,1]);axes=[ax,inset,section]
for a in axes:
 a.set_facecolor('#203744');a.tick_params(colors='#c0d9e4');a.set_aspect('equal');a.grid(alpha=.10)
 for sp in a.spines.values():sp.set_color('#7392a0')
 a.xaxis.label.set_color('#c0d9e4');a.yaxis.label.set_color('#c0d9e4');a.title.set_color('white')
raw_section(ax,COLD_OUTPUT/'case.stl',.90013,'#849aa5');ax.set(xlim=(-61,58),ylim=(-92,58),xlabel='X mm',ylabel='Y mm',title='Actual source-keyfield and full native conductor plan')
case=ld(D/'new-service-crop.step');keep=ld(D/'withdrawal.step');main=ld(D/'main.step')
sec(inset,case,'XY',12.0,'#8d9ea7',.6,.7);sec(inset,main,'XY',9.7,'#b0a9c0',.7,.5);sec(inset,keep,'XY',4.0,'#6f9f9f',1.1,.9)
inset.set(xlim=(-54,-19),ylim=(-90,-49),xlabel='X mm',ylabel='Y mm',title='Stationary female-tail end fanout (plan projection)')
leg=[]
for n,c in zip(names,colors):
 a=json.loads((A/(n+'.json')).read_text());w,_=native_path(a['points'],1.6);p=points(w)
 for g in [ax,inset]:g.plot(p[:,0],p[:,1],c=c,lw=1.8)
 for u,v in a['source_branch_points']:ax.plot([u[0],v[0]],[u[1],v[1]],c=c,ls=':',lw=1.3)
 x,y,z=a['source_tail']['xyz'];inset.add_patch(Circle((x,y),.625,fill=False,ec=c,lw=1.3));inset.text(x+(-.9 if x<-36 else .9),y+.15,a['pin'],color=c,fontsize=8,ha='right'if x<-36 else'left')
 leg.append(Line2D([],[],c=c,lw=2,label=f"{n.replace('column','C').replace('row','R').replace('-','')} {a['pin']}"))
# Actual corrected power centerlines from source replay audit.
pow=json.loads((D/'final-audit.json').read_text())['new']
for n,a in pow.items():
 p=points(native_path(a['points'],2.)[0]);c='#fa6e70'if n=='switch-positive-return'else '#e9e9e9'if n=='battery-negative-direct'else '#b28da5'
 for g in [ax,inset]:g.plot(p[:,0],p[:,1],c=c,lw=1.2,ls='--',alpha=.75)
inset.text(-37,-85,'PCB/male\nwithdrawal XY',color='#a3cece',fontsize=9,ha='center')
y=-71.90
sec(section,case,'XZ',y,'#839aa4',.9,1);sec(section,keep,'XZ',y,'#69c9ca',1.2,1);sec(section,main,'XZ',y,'#b5aacb',1,.8)
sec(section,ld(D/'battery-negative-direct-final-guard.step'),'XZ',y,'#e9e9e9',1.7,1)
for n,c in zip(names,colors):sec(section,ld(A/(n+'-guard.step')),'XZ',y,c,1.5,1)
section.set(xlim=(-53,-20),ylim=(-9,15),xlabel='X mm',ylabel='Z mm',title='Actual native section at C2 / B− lane (Y−71.90)')
fig.legend(handles=leg+[Line2D([],[],ls='--',c='#e9e9e9',label='corrected B−'),Line2D([],[],ls='--',c='#fa6e70',label='corrected B+'),Line2D([],[],ls='--',c='#b28da5',label='other power/reset'),Line2D([],[],ls=':',c='#d7d7d7',label='diode access guard')],ncol=6,loc='lower center',bbox_to_anchor=(.5,.035),labelcolor='white',frameon=False,fontsize=10)
fig.suptitle('MACRO15  •  Eight stationary matrix wires, removable controller',color='white',fontsize=20,fontweight='bold',y=.98)
fig.text(.5,.005,'Native swept centerlines with actual source sections; XY projected lines may cross at different heights. Purchased controller/diodes/solder unverified.',ha='center',color='#b4cad6',fontsize=11)
fig.subplots_adjust(top=.91,bottom=.15,left=.06,right=.97)
fig.savefig(A/'native-removable-matrix-routing.png',dpi=160,facecolor=fig.get_facecolor())
