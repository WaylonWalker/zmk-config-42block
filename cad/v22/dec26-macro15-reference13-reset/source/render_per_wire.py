"""Source-native one-wire-at-a-time engineering diagrams. Installed geometry
in correct assembly datum; actual reference13 wire STL triangles. No photos.
Run from macro15 after reference13 power/reset source and final case build.
"""
from pathlib import Path
import sys,json, numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.colors import ListedColormap
sys.path.insert(0,'../center-regular-u');from support_screen import load,mask_at
D=Path('power-harness');R=Path('..');M=Path('narrow-merged');W=D/'reference13-harness-v2';B=D/'reference13';O=D/'step-diagrams';O.mkdir(exist_ok=True)
body=M/'reset-harness-successor/case-RAW-REVIEW.stl';final=body.exists();body=body if final else M/'power-harness-successor/case-RAW-REVIEW.stl';t=load(body);xs=np.arange(-54,43,.18);ys=np.arange(-92,-36,.18);material=mask_at(t,.55013,xs,ys)
def transform(t,shift,rot=0):
 a=np.radians(rot);t=t.copy();t[:,:,:2]=t[:,:,:2]@np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]);t+=np.array(shift);return t
def poly(ax,mesh,color,alpha=1,coord=(0,1)):
 ax.add_collection(PolyCollection(mesh[:,:,list(coord)],facecolors=color,edgecolors='none',alpha=alpha,rasterized=True))
pack=load(D/'actual-measured-pack.stl');holder=load(R/'right-controller/positive-holder/out-v4-fit/nrf-holder-native-positioned.stl');holder=transform(holder-np.array([180,-60,0]),(-36,-91,0),-90);pcb=load(B/'ref13-macro-pcb.stl');gold=load(B/'ref13-macro-gold.stl');power=transform(load(R/'power-holder/out/power-holder-installed.stl'),(30,-43,0));reset=transform(load(R/'reset-hardware/out/reset-holder-local.stl'),(-5,-80.5,0),270)
r=json.loads((W/'reference13-power-reset.json').read_text());spec=[('battery-positive-feed','Red','Battery + → switch','Battery adapter +','Verified switch terminal A','#f94f49'),('switch-positive-return','Orange','Switch → board B+','Reference B+ pad','Verified switch terminal B','#ee9d26'),('battery-negative-direct','Black','Battery − → board B−','Battery adapter −','Reference B− pad','#1f2937'),('reset-RST','Violet','Reset → RST','Reset exit proxy','Reference RST pad','#8157ae'),('reset-GND','Cyan','Reset → GND','Reset exit proxy','Reference GND pad','#0d9eae')]
for i,(name,color,title,a,b,c)in enumerate(spec,1):
 q=r['paths'][name];p=np.array(q['points']);wire=load(W/f'{name}-wire.stl');fig,ax=plt.subplots(figsize=(10,6),facecolor='#f7f9fc');ax.set_facecolor('#fbfcfe');ax.imshow(material,extent=[xs[0],xs[-1],ys[0],ys[-1]],origin='lower',cmap=ListedColormap(['#fcfdff','#d9e0e9']),interpolation='nearest',alpha=.85)
 for mesh,k,alpha in [(holder,'#8ea9c2',.22),(pcb,'#287761',.62),(gold,'#ba9441',.65),(pack,'#d8bc81',.75),(power,'#6488a9',.40),(reset,'#b49bcf',.50)]:poly(ax,mesh,k,alpha)
 poly(ax,wire,c,1)
 for j,(p0,label)in enumerate([(p[0],a),(p[-1],b)]):
  xy=(p0[0],p0[1]);xoffset=4 if p0[0]<-33 else (-4 if p0[0]>22 else 3);yoffset=5 if p0[1]<-75 else 4;ax.annotate(label,xy,xytext=(xy[0]+xoffset,xy[1]+yoffset),fontsize=10,color='#20344b',ha='left' if xoffset>=0 else 'right',arrowprops=dict(arrowstyle='->',color=c,linewidth=1.5),bbox=dict(boxstyle='round,pad=.4',fc='white',ec='#d3dce5',alpha=.95))
 ax.set(xlim=(-54,42),ylim=(-92,-37),aspect='equal',xlabel='x · mm',ylabel='y · mm');ax.grid(alpha=.14);ax.set_title(f'{i}. {title}  ·  {color}  ·  actual native path {q["length_mm"]:.1f} mm',fontsize=15,fontweight='bold',color='#20354d',pad=12)
 status='actual native body + reference board wire projection' if final else 'actual power case; reset local relief candidate not yet final'
 fig.text(.5,.06,status+'  ·  cover removed for illustration  ·  assumed insulated OD0.7 mm',ha='center',fontsize=9,color='#53667b');fig.text(.5,.025,'Geometric path only; verify actual component pin identity, polarity, solder and strain relief. Height changes are represented by source CAD, not a 2D wire.',ha='center',fontsize=8,color='#647286');fig.subplots_adjust(left=.08,right=.98,top=.88,bottom=.15);fig.savefig(O/f'{i:02d}-{name}.png',dpi=150);plt.close(fig)
print('generated',len(spec),'actual native per-wire figures',flush=True)
