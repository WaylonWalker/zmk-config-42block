"""Actual native raw/STEP-derived plan-section render; no AI geometry.
Candidate local cut sections shown only if final case is not yet generated.
"""
import sys,math
from pathlib import Path
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.patches import Patch
sys.path.insert(0,'../center-regular-u');from support_screen import load,mask_at
D=Path('power-harness');M=Path('narrow-merged');C=M/'complete';R=Path('..');W=D/'v3';P=D/'v2';out=D/'macro15-native-power-routing.png';body=M/'power-harness-successor/case-RAW-REVIEW.stl';success=body.exists();body=body if success else M/'clean-ledge-successor/case-RAW-REVIEW.stl'
xs=np.arange(-59,57,.2);ys=np.arange(-91,57,.2);t=load(body);g=mask_at(t,.55013,xs,ys)
# Actual proposed cutter raw sections, not fabricated, from native BRep exports.
cut=np.zeros_like(g)
for n in ['reset-bypass','battery-positive-exit','switch-rise']:
 p=P/f'{n}-native-tool.stl'
 if p.exists():cut|=mask_at(load(p),.55013,xs,ys)
def trans(t,shift=(0,0,0),rot=0,orig=(0,0,0)):
 a=np.radians(rot);xy=t[:,:,:2]-np.array(orig[:2]);t=t.copy();t[:,:,:2]=xy@np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]])+np.array(shift[:2]);t[:,:,2]+=shift[2]-orig[2];return t
board=trans(load(R/'recovered-positive-hardware/out/nrf-v2-refined/nrf-v2-installed-pcb.stl'),shift=(-36,-91,0),rot=-90,orig=(180,-60,0));holder=trans(load(R/'right-controller/positive-holder/out-v4-fit/nrf-holder-native-positioned.stl'),shift=(-36,-91,0),rot=-90,orig=(180,-60,0));ph=trans(load(R/'power-holder/out/power-holder-installed.stl'),shift=(30,-43,0));sw=trans(load(R/'power-holder/out/power-switch-body-envelope.stl'),shift=(30,-43,0));reset=trans(load(R/'reset-hardware/out/reset-holder-local.stl'),shift=(-5,-80.5,0),rot=270)
# Render actual measured pack CAD if available, else explicitly outline exact measured envelope.
pack_path=D/'actual-measured-pack.stl'
if not pack_path.exists():
 import cadquery as cq
 q=cq.importers.importStep(str(C/'measured-pack-REVIEW.step')).val();q.exportStl(str(pack_path),.08,.15)
pack=load(pack_path)
wire_names=[('battery-positive-feed','#fa564d',51.6,'Battery + → switch'),('switch-positive-return','#ffad33',77.6,'Switch → board B+ proxy'),('battery-negative-direct','#252d3b',48.7,'Battery − → board B− proxy')]
fig,axes=plt.subplots(1,2,figsize=(16,10),facecolor='#f7f9fb',gridspec_kw={'width_ratios':[.7,1.30]});
for ax in axes:
 ax.set_facecolor('#fcfdff');ax.set_aspect('equal');ax.imshow(g,extent=[xs[0],xs[-1],ys[0],ys[-1]],origin='lower',cmap=matplotlib.colors.ListedColormap(['#f7f9fb','#ced5df']),interpolation='nearest',alpha=.85)
 if not success and cut.any():ax.contour(xs,ys,cut.astype(float),levels=[.5],colors=['#00a7bc'],linewidths=1.2,linestyles='--')
 for mesh,color,alpha in [(holder,'#91b5d4',.27),(board,'#247a65',.82),(pack,'#d2b478',.85),(reset,'#a181bd',.65),(ph,'#507da7',.55),(sw,'#656d78',.86)]:
  # All actual native triangle XY projected footprints; rasterized for readable planar diagram.
  ax.add_collection(PolyCollection(mesh[:,:,:2],facecolors=color,edgecolors='none',alpha=alpha,rasterized=True))
 for name,color,length,label in wire_names:
  t=load(W/f'{name}-wire.stl');ax.add_collection(PolyCollection(t[:,:,:2],facecolors=color,edgecolors='none',rasterized=True))
 ax.set_xlabel('x · mm');ax.set_ylabel('y · mm');ax.grid(alpha=.15);ax.tick_params(colors='#536477')
axes[0].set_xlim(-60,58);axes[0].set_ylim(-92,58);axes[0].set_title('Actual Macro15 native body · underside plan',fontsize=11)
axes[1].set_xlim(-54,42);axes[1].set_ylim(-92,-37);axes[1].set_title('Front cutaway · separate native wire solids',fontsize=12)
ax=axes[1]
for s,at,xytext in [('EEMB owner-measured pack',(12,-50),(10,-43)),('nRF source sled + representative PCB',(-36,-57),(-42,-46)),('Reset holder / route bypass',(-5,-76),(4,-63)),('Source switch & holder, pins rear',(30,-84),(13,-88)),('Representative board terminals',(-36,-86.15),(-52,-90))]:
 ax.annotate(s,at,xytext=xytext,fontsize=9,color='#223246',arrowprops=dict(arrowstyle='-',color='#627487',linewidth=.8),bbox=dict(boxstyle='round,pad=.35',fc='white',ec='#c9d2dc',alpha=.9))
handles=[Patch(fc=c,label=f'{l} · {mm:.1f} mm')for n,c,mm,l in wire_names]+[Patch(fc='#ced5df',label='Actual native case material at Z0.55')]
if not success:handles.append(Patch(facecolor='none',edgecolor='#00a7bc',linestyle='--',label='Proposed native local raceway outline'))
fig.legend(handles=handles,loc='lower center',ncol=2,frameon=False,bbox_to_anchor=(.5,.08),fontsize=10)
fig.suptitle('MACRO15 · POWER HARNESS ENGINEERING WITNESS',fontsize=20,fontweight='bold',color='#20354d',y=.96)
fig.text(.5,.035,'Source-native CAD geometry. Assumed 0.7 mm insulated wire. Actual switch pin identity, battery plug breakout and PCB solder/polarity need confirmation; not a production electrical assembly.',ha='center',fontsize=9,color='#4e5b70')
fig.subplots_adjust(left=.06,right=.98,top=.9,bottom=.18,wspace=.12);fig.savefig(out,dpi=160,facecolor=fig.get_facecolor());print(out)
