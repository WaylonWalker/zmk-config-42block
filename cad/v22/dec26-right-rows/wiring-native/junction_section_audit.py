"""Actual reference/candidate section audit and raw mesh topology cross-check.
Reference is only independent section evidence, never an operative CAD tool."""
import numpy as np,struct,argparse,json,math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
a=argparse.ArgumentParser();a.add_argument('--reference-stl',required=True,type=Path);a.add_argument('--native-before-stl',required=True,type=Path);a.add_argument('--native-after-stl',required=True,type=Path);a.add_argument('--out',required=True,type=Path);args=a.parse_args();out=args.out;out.mkdir(parents=True,exist_ok=True)
def tri(data):
 t=np.frombuffer(data[84:],dtype=[('n','<f4',(3,)),('p','<f4',(3,3)),('a','<u2')])['p'].astype(float);a=math.radians(-6);c,s=math.cos(a),math.sin(a);x=t[:,:,0].copy();y=t[:,:,1].copy();t[:,:,0]=x*c-y*s;t[:,:,1]=x*s+y*c;return t
def section(t,y):
 a=t[(t[:,:,1].min(1)<y)&(t[:,:,1].max(1)>y)];ls=[]
 for u in a:
  p=[]
  for i in range(3):
   v,w=u[i],u[(i+1)%3];d1,d2=v[1]-y,w[1]-y
   if d1*d2<0:p.append((v+(w-v)*(-d1)/(d2-d1))[[0,2]])
  if len(p)==2:ls.append(p)
 return np.array(ls)
def xs(section,z):
 a,b=section[:,0],section[:,1];m=(a[:,1]-z)*(b[:,1]-z)<0;a,b=a[m],b[m];return sorted((a[:,0]+(b[:,0]-a[:,0])*(z-a[:,1])/(b[:,1]-a[:,1])).tolist())
ref=tri(args.reference_stl.read_bytes()); before=tri(args.native_before_stl.read_bytes()); after=tri(args.native_after_stl.read_bytes())
rows=[]
for y in [48.8,49.5,51,52.394213,54,55.4]:
 ss=[section(t,y) for t in [ref,before,after]]
 for z in [.005,.015,.03,.05,.075,.1,.15,.25,.5,.9,1.2,1.6]:
  vals=[xs(s,z) for s in ss]; local=[[v for v in x if 132.5<v<136.7] for x in vals]; material=[bool(np.searchsorted(v,134.6229384)%2) for v in vals]
  rows.append(dict(y=y,z=z,outline_local_x=dict(zip(['original','before','after'],local)),material_at_web_test_x=dict(zip(['original','before','after'],material))))
assert not any(r['material_at_web_test_x']['after'] for r in rows if r['z']<=.5), 'source-informed relief failed mouth continuity'
(out/'junction-section-audit.json').write_text(json.dumps(dict(source='Independent original STL vs native before/after; section parity limited by source tessellation',rows=rows),indent=2))
y=52.394213;fig,axes=plt.subplots(1,3,figsize=(12,4),layout='constrained')
for ax,t,label,col in zip(axes,[ref,before,after],['Original reference','Native before row','Native after row + analytic mouth'],['#7f6151','#9da3b4','#297a86']):
 s=section(t,y);ax.add_collection(LineCollection(s,colors=col,lw=1.8));ax.set(xlim=(132.2,137),ylim=(-.15,2.15),aspect='equal',xlabel='Local X (mm)',ylabel='Z (mm)',title=label);ax.axvline(134.6229384,color='#c2622e',ls=':',lw=1);ax.grid(alpha=.18)
 ax.axhspan(0,.093946,alpha=.14,color='#df9b31');ax.text(132.35,.16,'analytic mouth height .094',fontsize=7)
fig.suptitle('Same cross section through source parallel Ø2 channels; local Y=52.394mm\nReference only / native geometry shown without mesh repair')
fig.savefig(out/'top-row-mouth-section.png',dpi=200)
print('section samples',len(rows),'source and after at lower test',sum(r['material_at_web_test_x']['after'] for r in rows if r['z']<=.5))
