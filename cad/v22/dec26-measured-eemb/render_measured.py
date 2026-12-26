"""Actual native projected review: battery and cavity plan, section. No fabricated installed connector."""
from measured_eemb import *
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
import numpy as np
from matplotlib.patches import Patch

def load(p):return cq.importers.importStep(str(p)).val()
def draw(ax,s,axes,c,alpha=1):
 vs,tri=s.tessellate(.07);v=np.array([tuple(a) for a in vs]);p=v[np.array(tri)][:,:,axes];ax.add_collection(PolyCollection(p,facecolors=c,edgecolors='none',alpha=alpha))
def clip(s,pos,axis):
 lo=[-80,-80,-30];sizes=[160,160,60];lo[axis]=pos-.012;sizes[axis]=.024
 return s.intersect(cq.Solid.makeBox(*sizes,V(*lo)))
parts=build();cavity=load('out/battery-m4-new-tool-local.step');door=load('out-flush-door/door-flush-local.step');wire=[load(O/f'partial-lead-{j}-local.step') for j in range(2)];fig,axs=plt.subplots(1,2,figsize=(11.5,6.8),gridspec_kw={'width_ratios':[1,1.3]});fig.patch.set_facecolor('#f4f7fa')
for ax in axs:ax.set_facecolor('#f4f7fa');ax.set_aspect('equal');ax.axis('off')
a=axs[0];draw(a,clip(cavity,3.5,2),[0,1],'#394d65');draw(a,parts['clearance'],[0,1],'#8ac9a8');draw(a,parts['foil'],[0,1],'#bccbd9');draw(a,parts['tape'],[0,1],'#d8a52a');draw(a,wire[0],[0,1],'#a72b34');draw(a,wire[1],[0,1],'#182330');a.set_xlim(-28,29);a.set_ylim(-32,31);a.set_title('Installed plan | native cavity',fontweight='bold');a.annotate('',(-14.96,26),(14.96,26),arrowprops={'arrowstyle':'<->','color':'#23374a','lw':1.4});a.text(0,27,'29.92 mm',ha='center',fontsize=10);a.annotate('',(-22,-21.75),(-22,21.75),arrowprops={'arrowstyle':'<->','color':'#23374a','lw':1.4});a.text(-24,0,'43.50 mm',rotation=90,ha='center',va='center',fontsize=10);a.annotate('33 mm partial\nlead path only\n(vertical pair)',(17.7,-2),(22,17),fontsize=9,ha='center',arrowprops={'arrowstyle':'->'});a.text(0,-29,'Taped end • no plug fit assumed',ha='center',fontsize=9)
a=axs[1];draw(a,clip(cavity,0,0),[1,2],'#394d65');draw(a,clip(parts['clearance'],0,0),[1,2],'#8ac9a8');draw(a,clip(parts['foil'],0,0),[1,2],'#bccbd9');draw(a,clip(parts['tape'],0,0),[1,2],'#d8a52a');draw(a,clip(door,0,0),[1,2],'#526f90');a.set_xlim(-34,44);a.set_ylim(-12,17);a.set_title('Native center section | door seated',fontweight='bold');a.annotate('',(-3,.35),(-3,6.81),arrowprops={'arrowstyle':'<->','lw':1.3});a.text(-5,3.6,'6.46 mm',ha='right',va='center',fontsize=9);a.annotate('2 mm exposed door',(-8,-3),(-13,-8),arrowprops={'arrowstyle':'->'},ha='center',fontsize=9);a.annotate('Source rounded roof',(-22,8),(-20,13),arrowprops={'arrowstyle':'->'},ha='center',fontsize=9);a.text(4,-10,'Nominal clearance guard: exact BRep overlap 0',ha='center',fontsize=9)
fig.suptitle('EEMB LP653042 • owner-measured positive',fontsize=20,fontweight='bold',color='#22384b',y=.98);fig.text(.5,.925,'Native parametric pouch  •  3.7 V / 820 mAh  •  full electrical routing not established',ha='center',fontsize=11,color='#40566d');fig.legend(handles=[Patch(facecolor='#394d65',label='Native cavity vacancy'),Patch(facecolor='#bccbd9',label='Pouch'),Patch(facecolor='#d8a52a',label='Taped end (visual est.)'),Patch(facecolor='#8ac9a8',label='Nominal clearance guard'),Patch(facecolor='#526f90',label='Flush door')],loc='lower center',ncol=3,fontsize=9,frameon=False,bbox_to_anchor=(.5,.055));fig.text(.5,.023,'Worst-case ambiguous 8.58 mm tape-band guard clips cavity roof 0.993 mm³; verify actual contact dimension. No compression.',ha='center',fontsize=9,color='#802f27');fig.subplots_adjust(top=.85,bottom=.15,wspace=.10);fig.savefig(O/'measured-eemb-native-fit.png',dpi=180)
