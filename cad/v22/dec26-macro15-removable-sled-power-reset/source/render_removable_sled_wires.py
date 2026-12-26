"""Actual native geometry projection of requested removable-sled-tail harness.
No photo inputs; native wire, source case, source mechanical frame/metal meshes."""
from pathlib import Path
import json,sys,numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.colors import ListedColormap
sys.path.insert(0,'../center-regular-u');from support_screen import load,mask_at
D=Path('power-harness');W=D/'removable-sled-harness';N=Path('../nrf-socket-sled/out-capture-gap-v2');R=Path('..');B=D/'reference13';O=W/'diagrams';O.mkdir(exist_ok=True)
t=load(Path('narrow-merged/reset-harness-successor/case-RAW-REVIEW.stl'));xs=np.arange(-54,43,.18);ys=np.arange(-92,-36,.18);material=mask_at(t,.55013,xs,ys)
def tr(t,shift,rot=0):
 a=np.radians(rot);t=t.copy();t[:,:,:2]=t[:,:,:2]@np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]);t+=np.array(shift);return t
def poly(ax,m,c,a=1,coord=(0,1)):
 ax.add_collection(PolyCollection(m[:,:,list(coord)],facecolors=c,edgecolors='none',alpha=a,rasterized=True))
pack=load(D/'actual-measured-pack.stl');pcb=load(B/'ref13-macro-pcb.stl');gold=load(B/'ref13-macro-gold.stl');power=tr(load(R/'power-holder/out/power-holder-installed.stl'),(30,-43,0));reset=tr(load(R/'reset-hardware/out/reset-holder-local.stl'),(-5,-80.5,0),270)
frame=load(N/'sled-main-native-direct.stl');keeper=load(N/'sled-keeper-native-direct.stl');female=load(N/'female-metal.stl');hous=load(N/'female-housing.stl')
r=json.loads((W/'mechanical-removable-sled-power-reset-candidate.json').read_text())
spec=[('battery-positive-feed','Red','Battery + to switch','#ee4944'),('switch-positive-return','Orange','Switch to B+ tail','#ee9a22'),('battery-negative-direct','Black','Battery − to B− tail','#2d3641'),('reset-RST','Violet','Reset to RST tail','#8359ad'),('reset-GND','Cyan','Reset to GND tail','#0a9fb5')]
def render(sel,fname,title):
 fig,(ax,az)=plt.subplots(1,2,figsize=(15,6.4),gridspec_kw={'width_ratios':[2.15,1]},facecolor='#f7f9fc');ax.set_facecolor('#fbfcfe');az.set_facecolor('#fbfcfe')
 ax.imshow(material,extent=[xs[0],xs[-1],ys[0],ys[-1]],origin='lower',cmap=ListedColormap(['#fcfdff','#d9e0e9']),interpolation='nearest',alpha=.85)
 for m,c,a in [(frame,'#8ea9c2',.25),(keeper,'#8ea9c2',.35),(hous,'#3e6278',.45),(pcb,'#287761',.55),(gold,'#ba9441',.60),(pack,'#d8bc81',.75),(power,'#6488a9',.4),(reset,'#b49bcf',.5),(female,'#bb923f',.70)]:poly(ax,m,c,a)
 for m,c,a in [(pcb,'#287761',.35),(frame,'#8ea9c2',.3),(keeper,'#8ea9c2',.35),(hous,'#3e6278',.50),(female,'#bb923f',.65)]:poly(az,m,c,a,(0,2))
 for i,(n,color,label,c)in enumerate(spec):
  if n not in sel:continue
  paths=r['paths'][n];wire=load(W/f'{n}-wire.stl');poly(ax,wire,c,1);poly(az,wire,c,.9,(0,2));p=np.array(paths['points']);ax.plot(p[0,0],p[0,1],'o',color=c,markersize=4);ax.plot(p[-1,0],p[-1,1],'o',color=c,markersize=4);ax.plot([],[],linewidth=3,color=c,label=f'{i+1}. {label} · {paths["native_length_mm"]:.1f}mm')
 ax.set(xlim=(-54,42),ylim=(-92,-37),aspect='equal',xlabel='X mm',ylabel='Y mm');az.set(xlim=(-52,-20),ylim=(-1,15),aspect='equal',xlabel='X mm',ylabel='Z mm');ax.grid(alpha=.15);az.grid(alpha=.15)
 az.axhline(12,color='#9d6e2d',linestyle='--',linewidth=.8);az.text(-51,12.45,'Stationary female solder tails z12',fontsize=8,color='#805a2c');az.set_title('Native side projection\nwire rises outside rails',fontsize=13,fontweight='bold',color='#20354d');ax.set_title('Actual underside routing plan • cover removed',fontsize=14,fontweight='bold',color='#20354d');ax.legend(loc='upper right',fontsize=8,frameon=True)
 fig.suptitle(title,fontsize=20,fontweight='bold',color='#20354d',y=.96);fig.text(.5,.055,'STATIC ONLY · old B+ / B− block downward PCB service · do not use before verified reroute · actual hardware/polarity unconfirmed',ha='center',fontsize=9,color='#53667b');fig.subplots_adjust(left=.065,right=.98,top=.84,bottom=.14,wspace=.2);fig.savefig(O/fname,dpi=150);plt.close(fig)
render([a[0]for a in spec],'00-removable-sled-all-five.png','Removable controller sled · five actual source-native wire routes')
for i,(n,c,l,co) in enumerate(spec,1):render([n],f'{i:02d}-{n}.png',f'{i}. {l} · stationary solder-tail design')
print('rendered actual native removable solder-tail wire diagrams',flush=True)
