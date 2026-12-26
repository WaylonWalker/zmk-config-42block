"""Independent full signed native geometry guard and exact raw numerical screen."""
from family import *
from family_proof import cut,valid
from pathlib import Path
import struct,numpy as np,json
P=Path('full-population-flat/center');O=P/'equivalent-rim';a=cq.importers.importStep(str(P/'center-full-native.step')).solids().val();b=cq.importers.importStep(str(O/'center-native-source-equivalent.step')).solids().val();assert valid(a) and valid(b);missing=cut(a,b);added=cut(b,a);print('native signed',missing.Volume(),added.Volume(),flush=True);assert max(missing.Volume(),added.Volume())<1e-5
x=(O/'center-native-source-equivalent-RAW.stl').read_bytes();t=np.frombuffer(x,offset=84,dtype=[('n','<f4',(3,)),('p','<f4',(3,3)),('a','<u2')])['p'].astype(float);areas=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2;report=dict(signed_missing_mm3=missing.Volume(),signed_added_mm3=added.Volume(),numerical_min_triangle_area_mm2=float(areas.min()),triangles_below_1e_10_mm2=int((areas<1e-10).sum()),exact_zero_area=int((areas==0).sum()));print(report,flush=True);(O/'whole-native-equivalence-numeric.json').write_text(json.dumps(report,indent=2))
