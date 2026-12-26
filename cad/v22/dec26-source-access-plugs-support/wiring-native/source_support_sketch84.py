"""Native authored breakaway controller access support Sketch84 / Extrude57.
Source support x117..125 y−73..−47, target actual controller native cap z14,
offset .2 toward floor -> support roof z13.8. Fillet33 R2, Chamfer20 1mm
both caps. Source Sketch86 slot Ø4 center distance12 x121,y−60, Extrude59
REMOVE depth8 targets earlier separate Extrude49 body, NOT Sketch84. Expose
slot only as separate editable source tool, never cut this core. Source Sketch81 Ø.1 connector pin goes
toward original roof; source Sketch92 Ø.1 connects source Sketch90 support.
Print-in-place optional physical support, not permanent functional material.
No original model operand.
"""
from dataclasses import dataclass
import json
from row_route_native import R,V,cut,fuse,intersect,layout,marker,fastover,load,cq
@dataclass(frozen=True)
class Support84:
 xmin:float=117.;xmax:float=125.;ymin:float=-73.;ymax:float=-47.
 controller_nominal_roof:float=14.
 source_roof_gap:float=.2
 fillet:float=2.
 cap_chamfer:float=1.
 slot_diameter:float=4.
 slot_centers:float=12.
 slot_depth:float=8.
 pin_diameter:float=.1
 pin_x:float=121.
 pin_y:float=-60.
 @property
 def height(self):return self.controller_nominal_roof-self.source_roof_gap
def core(p=Support84()):
 b=cq.Solid.makeBox(p.xmax-p.xmin,p.ymax-p.ymin,p.height,V(p.xmin,p.ymin,0));es=[e for e in b.Edges() if e.BoundingBox().zlen>p.height-.001];assert len(es)==4
 f=b.fillet(p.fillet,es);assert f.isValid()
 caps=[e for e in f.Edges() if (abs(e.BoundingBox().zmin)<1e-6 and abs(e.BoundingBox().zmax)<1e-6) or (abs(e.BoundingBox().zmin-p.height)<1e-6 and abs(e.BoundingBox().zmax-p.height)<1e-6)];assert len(caps)==16
 s=f.chamfer(p.cap_chamfer,None,caps);assert s.isValid() and len(s.Solids())==1
 slot=cq.Workplane('XY').center(p.pin_x,p.pin_y).slot2D(p.slot_centers+p.slot_diameter,p.slot_diameter,angle=90).extrude(p.slot_depth).val();return s,slot
def pins(p=Support84()):
 # Authored Ø.1 source Sketch81/92; physical printability depends on nozzle.
 # Pin ends at source exact nominal roof or offset cavity cap per source
 # selection; explicit nominal source feature vs actual functional cavity.
 q=cq.Solid.makeCylinder(p.pin_diameter/2,p.controller_nominal_roof,V(p.pin_x,p.pin_y,0));r=cq.Solid.makeCylinder(.05,10.2,V(146.03474938162597,-33.392732898700955,0));return q,r
if __name__=='__main__':
 p=Support84();s,sl=core(p);out=R/'out';a=load(out/'sketch73-final-access-source-tool.step');b=load(out/'sketch68-final-access-source-tool.step');c=load(out/'sketch90-right-retained-core-source-tool.step');pin81,pin92=pins(p)
 rep=dict(source='Sketch84 / Extrude57 nominal controller cap14 minus source .2 =13.8; true R2/1 native, Sketch86 4mm slot diameter and12 center distance/8 depth targets earlier Extrude49; slot NOT cut into this source core; source .1 pins separate until exact actual attachment',core_valid=s.isValid(),core_solids=len(s.Solids()),core_volume=s.Volume(),slot_volume=sl.Volume(),core_outside_final_source_negative_mm3=cut(s,a).Volume(),core90_outside_final_source_negative_mm3=cut(c,b).Volume(),core_pair_positive_overlap=fastover(s,c),marker_guard=[fastover(s,marker(k,'right')) for k in layout()],source84_upper_z=p.height,source73_actual_access_roof_z=14.2,local_roof_gap=14.2-p.height,source90_upper_z=10,source68_actual_access_roof_z=10.2,source90_local_roof_gap=.2,pin81_nominal_roof_z=14.,pin92_nominal_roof_z=10.2)
 for n,q in [('sketch84-controller-removable-source-core-exact',s),('sketch86-removal-slot-tool',sl),('sketch81-controller-source-pin',pin81),('sketch92-outboard-source-pin',pin92)]:cq.exporters.export(q,str(out/(n+'.step')));q.exportStl(str(out/(n+'.stl')),.025,.1)
 (out/'source-sketch84-90-support-exact-proof.json').write_text(json.dumps(rep,indent=2));print(rep,flush=True)
