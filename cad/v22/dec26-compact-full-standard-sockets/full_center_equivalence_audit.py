"""Whole signed native material guard on compact integrated rim-equivalent center."""
from pathlib import Path
import sys,json,numpy as np
P=Path('../joined-compact36');sys.path.insert(0,str(P.resolve()));from family import *
from family_proof import cut,valid
O=Path('full-fit/rim-equivalence');a=cq.importers.importStep('full-fit/center-native-M4-socket.step').solids().val();b=cq.importers.importStep(str(O/'center-native-source-equivalent.step')).solids().val();assert valid(a) and valid(b);m=cut(a,b);e=cut(b,a);print('whole native signed',m.Volume(),e.Volume(),flush=True);assert max(m.Volume(),e.Volume())<1e-5
rows=[]
for n in ['center-native-source-equivalent-RAW','center-native-source-equivalent-STEP-RAW']:
 f=O/(n+'.stl');t=np.frombuffer(f.read_bytes(),offset=84,dtype=[('n','<f4',(3,)),('p','<f4',(3,3)),('a','<u2')])['p'].astype(float);areas=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2;rows.append(dict(file=n,exact_zero=int((areas==0).sum()),minimum_area_mm2=float(areas.min()),below_5e_minus_10=int((areas<5e-10).sum()),small_triangle_coords=t[np.where(areas<5e-10)[0]].tolist()));print(rows[-1],flush=True)
(O/'whole-native-equivalence-numerical.json').write_text(json.dumps(dict(missing_mm3=m.Volume(),added_mm3=e.Volume(),native_valid=True,raw_numeric=rows),indent=2))
