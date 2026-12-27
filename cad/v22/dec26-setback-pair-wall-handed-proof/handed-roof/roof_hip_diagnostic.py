"""Local native 45deg hip concept only; verify roof inclusion and 2D layer-growth corner.
No edits or new coupons; failed growth is a blocker, not a support waiver."""
from pathlib import Path
import argparse,json,math,sys
import cadquery as cq
from cadquery import Vector as V
import numpy as np
A=argparse.ArgumentParser();A.add_argument('proof',type=Path);a=A.parse_args();d=a.proof
def load(n):return cq.importers.importStep(str(d/(n+'.step'))).val()
def vol(q):return sum(s.Volume(1e-8)for s in q.Solids())
def bb(q):
 b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
R=json.loads((d/'handed-root-audit.json').read_text());out=[]
for i,s in enumerate(R['existing_root']):
 need=load(f'station-{i}-roof-support-requiring-root')
 # exact native linear support function for x return at 45 across the part
 # of guard not supported by baseline original side-positive or far side host.
 slab=cq.Solid.makeBox(4,20,23,V(.05,-10,0));q=need.intersect(slab).clean()
 assert q.isValid() and len(q.Solids())==1
 a45=q.rotate((0,0,0),(0,1,0),45);zreq=4.05+math.sqrt(2)*a45.BoundingBox().zmax
 oldmiss=load(f'station-{i}-roof_guard-existing-root-missing')
 b=oldmiss.BoundingBox();yc=(b.ymin+b.ymax)/2
 # Conceptual Y-closing hip material over the actual missing roof volume,
 # built from a native triangular YZ section extruded through existing X-root.
 # z=18.5 lower plane coincides with full original X root, then Y tapers at
 # exactly 45 to apex z22.5; no change to visible top slit plane.
 z0=18.5;end=22.5;w=end-z0
 pts=[V(.05,yc-w,z0),V(.05,yc+w,z0),V(.05,yc,end),V(.05,yc-w,z0)]
 wire=cq.Wire.makePolygon(pts);hip=cq.Solid.extrudeLinear(cq.Face.makeFromWires(wire),V(4.10,0,0));assert hip.isValid()
 left=oldmiss.cut(hip).clean();assert left.isValid()
 # Native hip shape is supported itself; complement center layer growth
 # must also obey <=1mm/mm at the diagonal X/Y intersection.
 # Analytic exact 2D projection from same native planar masks, conservative
 # 0.2mm layer height. Euclidean buffer support check (not real slicer).
 # Exact analytical counterexample for complementary center growth:
 # after both orthogonal 45 planes retreat by dz, the new center
 # corner needs simultaneously dx=dz and dy=dz. At a point epsilon
 # within that corner, prior center support lies at Euclidean distance
 # sqrt(2)*(dz-eps)>dz (or x<=.05 which is farther). This does not
 # depend on mesh resolution and is a conservative native local witness.
 rows=[];dz=.2;eps=.02
 for z in (19.7,20.3,20.9,21.5,22.1):
  prior=z-dz;xp=.05+prior-z0;xn=.05+z-z0
  yp=yc+end-prior;yn=yc+end-z
  point=(xn-eps,yn+eps,z)
  dist_to_previous_corner=math.hypot(point[0]-xp,point[1]-yp)
  dist_to_left_support=point[0]-.05
  dist=min(dist_to_previous_corner,dist_to_left_support)
  # At these interior layers, the backward quarter-circle growth deficit
  # has exact area dz²*(1-pi/4) per corner (2 corners) in the ideal
  # mask if no other material exists; actual source may have less support.
  assert not hip.isInside(V(*point),1e-8)
  assert dist>dz
  rows.append(dict(z_mm=z,witness_xyz=point,previous_corner_xy=[xp,yp],prior_support_min_distance_mm=dist,allowed_growth_mm=dz,unsupported_beyond_45deg_area_mm2=2*dz*dz*(1-math.pi/4)))
 result={'station':i,'native_required_X_return_z_mm':zreq,'minimum_extra_height_mm':max(0,zreq-23.),'hip_center_y_mm':yc,'native_hip_volume_mm3':vol(hip),'uncovered_existing_roof_guard_mm3':vol(left),'hip_polygon_native_layer_screen':rows,'max_area_beyond_45_mm2':max(z['unsupported_beyond_45deg_area_mm2']for z in rows),'scope':'conceptual planar mask only; true full source case, source route guards, secondary Y float not tested. Failed complementary center growth cannot be accepted as support-free.'}
 out.append(result);cq.exporters.export(hip,str(d/f'station-{i}-concept-45-Y-hip.step'))
 print(result,flush=True)
(d/'45-roof-hip-diagnostic.json').write_text(json.dumps({'scope':'native exact linear roof X constraint and a rejected/nonqualified conceptual 45deg Y hip; no final case or physical release','stations':out},indent=2))
