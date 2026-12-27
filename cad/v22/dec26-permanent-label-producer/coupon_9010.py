"""Future source-native TMK-9010 R02 candidate; not executed or print-certified.

Prospective CURRENT named-source coupon with integral front stock label land.
Historical R01 native equivalence remains unverified and is optional comparison only.
This is a new engineering revision protecting the current trusted V9a interface.
Frozen native V9a cutter and mathematical Ø.05 marker unchanged.
"""
from pathlib import Path
import json,math,sys
import cadquery as cq
V=cq.Vector
def require(b,m):
 if not b:raise ValueError(m)
def volume(s):return sum(q.Volume(1e-8)for q in s.Solids())
def build(repo,params,helper):
 """Return actual shape, explicit safe face, safe volume and native witnesses."""
 source=Path(repo)/params['negative_source'];sys.path.insert(0,str(source))
 from assemble_negative_v9 import build as negative
 from serial_ops import cut,intersect,fuse
 for name in ('assemble_negative_v9','serial_ops','pin_tools','rail_web_v9','seat_upper','socket_base','socket_junctions_v5','socket_profile','wire_exit'):
  require(name in sys.modules and Path(sys.modules[name].__file__).resolve()==(source/(name+'.py')).resolve(),'unexpected native source dependency '+name)
 def box(p):return cq.Solid.makeBox(p['width'],p['length'],p['z_height'],V(*p['origin']))
 def one(q,name):require(q.isValid()and len(q.Solids())==1,name);return q
 stock=box(params['original_stock_mm']);land=box(params['label_land_mm'])
 require(params['source_marker_diameter_mm']==.05,'original topology-only marker unchanged')
 n=one(negative(marker_diameter=.05),'frozen source V9a')
 original=one(cut(stock,n),'original 26x34 production coupon')
 # No new stock may affect a source negative; the source Y extent must be
 # wholly clear of new integral front label land.
 require(n.BoundingBox().ymin>land.BoundingBox().ymax,'label land intersects actual source negative extent')
 wide=one(fuse(stock,land),'integral stock union')
 body=one(cut(wide,n),'exact native stock cut')
 restricted=one(intersect(body,stock),'actual original stock witness')
 changes=[volume(cut(original,restricted)),volume(cut(restricted,original))]
 require(max(changes)<1e-7,'added label stock changed original functional coupon')
 marker=cq.Solid.makeCylinder(.025,.5,V(-.635,3.81,2.2))
 before=volume(intersect(original,marker));after=volume(intersect(body,marker))
 expected=math.pi*.025**2*.5
 require(abs(before-expected)<1e-10 and abs(after-expected)<1e-10,'source marker changed')
 safe=box(params['safe_label_volume_mm'])
 require(safe.BoundingBox().ymax<stock.BoundingBox().ymin,'label safe volume touches original functional stock')
 top=[f for f in body.Faces()if f.geomType()=='PLANE'and f.normalAt().z>.999 and abs(f.BoundingBox().zmax-params['label']['origin'][2])<1e-7]
 require(bool(top),'no actual safe top face')
 # Pick the actual native planar face containing the explicit front land origin,
 # not a fabricated surface. The label helper independently checks footprint.
 o=V(*params['label']['origin'])
 candidates=[f for f in top if f.distance(cq.Vertex.makeVertex(o.x,o.y,o.z))<1e-7]
 require(len(candidates)==1,'ambiguous or missing actual face at label datum')
 guards={'marker':helper.Guard(marker),'seat':helper.Guard(stock),'mate':helper.Guard(stock),
 'fastener':helper.Guard(not_applicable_reason='Single isolated MX fit coupon has no fastener feature.'),
 'wire':helper.Guard(stock),'route':helper.Guard(stock)}
 return body,candidates[0],safe,guards,{
  'scope':'same-current-source stock witness only; not historical R01 equivalence or physical fit',
  'original_coupon_directed_difference_mm3':changes,'marker_before_mm3':before,'marker_after_mm3':after,
  'source_negative_ymin':n.BoundingBox().ymin,'label_land_ymax':land.BoundingBox().ymax}
