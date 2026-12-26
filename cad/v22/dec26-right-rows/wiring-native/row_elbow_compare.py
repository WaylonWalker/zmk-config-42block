"""Original-reference sectional nearest distance screen for candidate elbows.
Only actual native crop exports and original mesh sections; no reference geometry
fed into CAD or tool generation. Candidate selection on sampled contours."""
import numpy as np,math,argparse,json
from pathlib import Path
from scipy.spatial import cKDTree
a=argparse.ArgumentParser();a.add_argument('--reference-stl',required=True,type=Path);a.add_argument('--native-crop-dir',required=True,type=Path);a.add_argument('--out',required=True,type=Path);args=a.parse_args();out=args.out;out.mkdir(parents=True,exist_ok=True)
def tri(data):
 t=np.frombuffer(data[84:],dtype=[('n','<f4',(3,)),('p','<f4',(3,3)),('a','<u2')])['p'].astype(float);a=math.radians(-6);c,s=math.cos(a),math.sin(a);x=t[:,:,0].copy();y=t[:,:,1].copy();t[:,:,0]=x*c-y*s;t[:,:,1]=x*s+y*c;return t
centers=np.array([[116.2,60],[116.2,56],[135.2,56],[135.2,42]])
def section(t,z):
 tr=t[(t[:,:,2].min(1)<z)&(t[:,:,2].max(1)>z)];ls=[]
 for u in tr:
  p=[]
  for i in range(3):
   a,b=u[i],u[(i+1)%3]
   if (a[2]-z)*(b[2]-z)<0:p.append((a+(b-a)*(z-a[2])/(b[2]-a[2]))[:2])
  if len(p)==2:
   n=max(2,int(np.linalg.norm(p[1]-p[0])/.025)+1);ls.extend(np.linspace(p[0],p[1],n))
 a=np.asarray(ls);return a
orig=tri(args.reference_stl.read_bytes()); names=['corner-miter-0','corner-tangent-spine-1.25','corner-tangent-spine-1.5']; candidates={n:tri((args.native_crop_dir/(n+'.stl')).read_bytes()) for n in names}; report={n:[] for n in names}
for z in [.05023,.30023,.80023,1.10023,1.70023]:
 a=section(orig,z);ss={n:section(t,z) for n,t in candidates.items()}
 for i,o in enumerate(centers):
  ar=a[np.linalg.norm(a-o,axis=1)<2.5]
  for n,s in ss.items():
   sr=s[np.linalg.norm(s-o,axis=1)<2.5]
   if not len(ar) or not len(sr):continue
   # compare only regions within 1.8mm of nominal corner; allow nearest
   # query on larger 2.5mm region to avoid finite-window clipping bias.
   aq=ar[np.linalg.norm(ar-o,axis=1)<1.8];sq=sr[np.linalg.norm(sr-o,axis=1)<1.8]
   x=cKDTree(sr).query(aq)[0];y=cKDTree(ar).query(sq)[0]
   report[n].append(dict(z=z,center=o.tolist(),orig_samples=len(x),native_samples=len(y),mean_orig_to_native=float(x.mean()),mean_native_to_orig=float(y.mean()),p95_orig_to_native=float(np.percentile(x,95)),p95_native_to_orig=float(np.percentile(y,95)),max_orig_to_native=float(x.max()),max_native_to_orig=float(y.max())))
sumry={n:{'section_count':len(rs),'mean_symmetric_mm':sum((x['mean_orig_to_native']+x['mean_native_to_orig'])/2 for x in rs)/len(rs),'mean_section_p95_mm':sum((x['p95_orig_to_native']+x['p95_native_to_orig'])/2 for x in rs)/len(rs),'worst_mm':max(max(x['max_orig_to_native'],x['max_native_to_orig']) for x in rs)} for n,rs in report.items()}; (out/'row-elbow-original-section-comparison.json').write_text(json.dumps(dict(method='section contour nearest distance, samples .025mm five z-levels, four elbow boxes; original audit only',summary=sumry,sections=report),indent=2));print(sumry,flush=True)
