"""Actual right source-native regular row geometry diagram + proven rail guides.
Only actual raw native output sections, source-native route centerlines. GPIO
labels are historical firmware logical mapping, not physical terminal proof."""
import numpy as np, math, json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from row_route_native import R,P,Trace,Layout,layout,rotate
from right_regular_miter_all import Ends
out=R/'out';p=Trace();lay=Layout();data=(out/'right-all-regular-miter.stl').read_bytes();t=np.frombuffer(data[84:],dtype=[('n','<f4',(3,)),('p','<f4',(3,3)),('a','<u2')])['p'].astype(float)
def section(z):
 a=t[(t[:,:,2].min(1)<z)&(t[:,:,2].max(1)>z)];ls=[]
 for u in a:
  q=[]
  for i in range(3):
   v,w=u[i],u[(i+1)%3];d,e=v[2]-z,w[2]-z
   if d*e<0:q.append((v+(w-v)*(-d)/(e-d))[:2])
  if len(q)==2:ls.append(q)
 return np.array(ls)
fig,axs=plt.subplots(2,1,figsize=(12,11),layout='constrained');colors=['#e17a3a','#3586b8','#27856a'];rowpins={2:'P0.10',1:'P0.09',0:'P1.04'};colpins=['P0.17','P0.20','P0.22','P0.24','P1.00','P0.11'];
for ax,z,title in zip(axs,[.90013,4.00013],['Actual native underside section Z=.90013mm — three regular row channels CUT','Actual native section Z=4.00013mm — six existing continuous rail guides, guard-proven']):
 ax.add_collection(LineCollection(section(z),colors='#a3aab4',alpha=.65,lw=.55));ax.set(xlim=(43,187),ylim=(-26,81),aspect='equal',xlabel='World X (mm)',ylabel='World Y (mm)',title=title);ax.grid(alpha=.16)
for row,color in zip([2,1,0],colors):
 src=__import__('row_route_native').pts(p,lay,row);x,y,z=src[-1];src[-1]=(x+{2:Ends().top_outer_reach_extra,1:Ends().middle_outer_reach_extra,0:0}[row],y,z);xy=np.array([rotate(x,y,6) for x,y,z in src]);axs[0].plot(xy[:,0],xy[:,1],color=color,lw=2.4,label=f'Firmware row {2-row} · {rowpins[row]} (logical)');axs[0].scatter(xy[-1,0],xy[-1,1],color=color,s=24,zorder=4)
 for i,k in enumerate(layout()):
  if k['rotation']!=6:continue
  x,y=rotate(k['x'],k['y'],-6);c=round((x-70)/19);st=[0,0,8,4,-10,-10][c]
  if abs(y-row*19-st)>1e-6:continue
  aa=rotate(x+p.branch_x,y+p.branch_y,6);bb=rotate(x+p.branch_x,y+p.branch_y+p.branch_length,6);axs[0].plot([aa[0],bb[0]],[aa[1],bb[1]],color=color,lw=1.6);axs[0].text(k['x'],k['y']-3,f'K{i+1}',fontsize=7,ha='center',color='#34404a')
for i,c in enumerate(colpins):
 x=70+19*i-9;y=[0,0,8,4,-10,-10][i]-17.71;a=rotate(x,y,6);b=rotate(x,y+66.5,6);col=plt.cm.tab10(i);axs[1].plot([a[0],b[0]],[a[1],b[1]],lw=3,color=col,alpha=.85,label=f'C{i+6} · {c} (logical)');axs[1].text(b[0],b[1]+2,c,ha='center',fontsize=8,color=col)
axs[0].legend(loc='lower right',fontsize=8);axs[1].legend(loc='lower right',fontsize=8,ncol=2);fig.suptitle('PORTA JOHN · actual native right regular wiring proof\n18 key branches + 3 original-axis row paths; 6 geometric continuous guide rails',fontsize=14,fontweight='bold');fig.text(.5,.009,'Source miter interim; original R1 edge blend, thumb routes, terminal pads and electrical isolation not certified. No geometry altered for illustration.',ha='center',fontsize=8,color='#666')
fig.savefig(out/'right-all-regular-actual-diagram.png',dpi=180)
