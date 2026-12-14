import json,zipfile,sys,math
from pathlib import Path
import numpy as np
from shapely.geometry import Polygon,box,Point
from shapely.ops import unary_union
from shapely.affinity import rotate,translate
from shapely.geometry.polygon import orient
R=Path(__file__).resolve().parents[1]
profiles_source=Path(sys.argv[1])
if profiles_source.is_dir():
 D=json.loads((profiles_source/'layout/section-profiles.json').read_text())
else:
 D=json.loads(zipfile.ZipFile(profiles_source).read('porta-john-v3/layout/section-profiles.json'))
keys=[k for k in json.loads((R.parent/'layout/firmware-geometry.json').read_text())['keys'] if k['hand']=='right']
# Thumb-first ordering avoids a near-coincident boolean at the oversized thumb
# clearance after 18 regular cuts. This changes operation order only; the
# measured key centers and rotations remain exact.
keys=[k for k in keys if k.get('thumb')]+[k for k in keys if not k.get('thumb')]
caps=unary_union([translate(rotate(box(-10,-10,10,10),k['rotation'],origin=(0,0)),k['x'],k['y']) for k in keys])
def section(z):
 a=min(D['right_body'],key=lambda a:abs((a['z0']+a['z1'])/2-z));return unary_union([Polygon(p['outer'],p.get('holes',[])) for p in a['polygons']]).buffer(0)
def filled(z):
 p=unary_union([section(z),caps.buffer(.06)]).buffer(.12).buffer(-.12);p=max(p.geoms,key=lambda p:p.area) if p.geom_type=='MultiPolygon' else p
 return Polygon(p.exterior).simplify(.075,preserve_topology=True)
# Recover outer blank with cap wells restored. Below z=12, union measured upper section
# contours to fill open cavities, not a claim of exact low-level mating surfaces.
base=unary_union([filled(11.5),filled(15.5)]).buffer(0);base=Polygon(base.exterior)
# use fixed outline landmarks along normalized perimeter; each ring has same count.
# rotate ring start to the inner end of the rear edge, CCW.
def resample(poly,n=320):
 poly=orient(poly,sign=1); l=poly.exterior; start=l.project(Point(108.54,77)); return np.array([l.interpolate((start+i*l.length/n)%l.length).coords[0] for i in range(n)])
profiles=[]
for z,p in [(0,base.buffer(-.375)),(.75,base),(11.5,base),(13.5,filled(13.5)),(15.5,filled(15.5)),(17.5,filled(17.5)),(19.25,filled(19.25)),(20.75,filled(20.75)),(21.75,filled(21.75)),(22.75,filled(22.75)),(23,filled(22.75).buffer(-.25))]:
 if p.geom_type!='Polygon': raise ValueError((z,p.geom_type))
 q=resample(p);assert Polygon(q).is_valid
 profiles.append([z,np.round(q,6).tolist()])
(R/'layout/right-blank-profiles.json').write_text(json.dumps({'status':'experimental filled exterior; inferred lower outline, approximate top and assembly seam','profiles':profiles},indent=2))
sc=lambda x: '('+','.join(str(float(v)) for v in x)+')'
loft='_right_blank = loft([\n'+',\n'.join('('+str(z)+', ['+','.join(sc(q) for q in ps)+'])' for z,ps in profiles)+'\n])\n'
(R/'native/porta-right-blank.sculta').write_text('units("mm")\n'+loft+'right_blank = _right_blank\n')
source=Path(sys.argv[2]).read_text().replace('mx_negative = ','_mx_negative = ')
lines=[source,'\n# v10 experimental measured exterior. Not fit or wall certified.\n',loft,'right_body = _right_blank\n']
for k in keys:
 n=k['position'];lines += [f'_seat_{n} = _mx_negative | rot(0,0,{k["rotation"]}) | move({k["x"]},{k["y"]},0)\n',f'right_body = right_body | cut(_seat_{n})\n']
# A 0.4 mm-wide structural bridge reconnects each retained hot-swap socket core
# to the housing. Add these only after all cuts so they cannot change cut order.
for k in keys:
 n=k['position'];lines += [f'_seat_bridge_{n} = box(1.0,0.4,socket_inner_top,z0=0) | move(8.99,4.5,0) | rot(0,0,{k["rotation"]}) | move({k["x"]},{k["y"]},0)\n',f'right_body = right_body | add(_seat_bridge_{n})\n']
(R/'native/porta-right-seats.sculta').write_text(''.join(lines))
# Independent CAD loft from the same vertex correspondence. Use original STEP tool,
# not the native approximate tool; comparison is only construction feasibility.
if '--cad' in sys.argv:
 import cadquery as cq,trimesh
 (R/'reference-preview').mkdir(parents=True,exist_ok=True)
 wires=[cq.Wire.makePolygon([cq.Vector(p[0],p[1],z) for p in ps],close=True) for z,ps in profiles]
 solid=cq.Solid.makeLoft(wires,ruled=True);print('blank',solid.isValid(),solid.Volume(),flush=True)
 assert solid.isValid(); cq.exporters.export(solid,str(R/'reference-preview/right-blank.step'))
 cq.exporters.export(solid,str(R/'reference-preview/right-blank.stl'),tolerance=.05,angularTolerance=.3)
 tool=cq.importers.importStep(sys.argv[3]).solids().val(); report=[]
 for k in keys:
  t=tool.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0)); old=solid.Volume(); s=solid.cut(t);v=s.Volume();valid=s.isValid();count=len(s.Solids());print(k['position'],old-v,valid,count,flush=True);report.append({'position':k['position'],'removed_mm3':old-v,'valid':valid,'solids':count});
  if not valid or count!=1 or old-v<100:break
  solid=s
  if len(report)==2:
   cq.exporters.export(solid,str(R/'reference-preview/right-two-seats.step'))
 (R/'generated/right-seat-report.json').write_text(json.dumps({'status':'independent OCC test with original STEP cutter, not Sculta','stages':report},indent=2))
 cq.exporters.export(solid,str(R/'reference-preview/right-seats-review.stl'),tolerance=.06,angularTolerance=.3)
