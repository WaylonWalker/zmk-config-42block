"""Optional lighter co-print support in existing source-informed controller
envelope. Real native vertical ribs and top plate; no case geometry changes.
Original merged support49/52 feature not claimed exact. Equal rib distribution
keeps all top pad edges within .9mm of end rib and bridge span bounded by
pitch-rib_width. Physical slice/print validation remains required.
"""
from dataclasses import dataclass
import json,math,cadquery as cq
from row_route_native import R,V,fuse,intersect,cut,load
@dataclass(frozen=True)
class Light:
 rib_width:float=1.2
 max_pitch:float=7.5
 top_skin:float=.8
 end_rib_inset:float=1.5
def variant(base,x0,x1,y0,y1,h,p=Light()):
 extent=x1-x0-2*p.end_rib_inset;n=math.ceil(extent/p.max_pitch);pitch=extent/n;xs=[x0+p.end_rib_inset+i*pitch for i in range(n+1)];y=(y0+y1)/2
 masks=[cq.Solid.makeBox(x1-x0+2,y1-y0+2,p.top_skin,V(x0-1,y0-1,h-p.top_skin))]
 masks += [cq.Solid.makeBox(p.rib_width,y1-y0+2,h,V(x-p.rib_width/2,y0-1,0)) for x in xs]
 masks.append(cq.Solid.makeBox(x1-x0+2,p.rib_width,h,V(x0-1,y-p.rib_width/2,0)))
 q=intersect(base,fuse(masks[0],*masks[1:]));assert q.isValid() and len(q.Solids())==1;return q,dict(x_rib_stations=xs,actual_pitch=pitch,maximum_nominal_internal_bridge_mm=pitch-p.rib_width,nominal_x_edge_overhang_mm=p.end_rib_inset-p.rib_width/2,top_skin_mm=p.top_skin,rib_width_mm=p.rib_width)
if __name__=='__main__':
 out=R/'out';c=load(R.parent.parent/'right-controller'/'out-v3'/'controller-positioned.step');rows=[]
 for n,x0,x1,y0,y1,h in [('76-main',146,175,-72,-48,13.8),('79-lower-extension',134,146,-74,-46,7.8)]:
  b=load(out/(n+'-optional-controller-support.step'));q,g=variant(b,x0,x1,y0,y1,h);r=dict(name=n,source='deliberate lightweight native optional variant inside source-informed removable block envelope',native_valid=q.isValid(),solids=len(q.Solids()),material_volume_mm3=q.Volume(),old_solid_volume_mm3=b.Volume(),material_fraction=q.Volume()/b.Volume(),source_envelope_outside_mm3=cut(q,b).Volume(),source_controller_cavity_outside_mm3=cut(q,c).Volume(),**g);print(r,flush=True);rows.append(r);cq.exporters.export(q,str(out/(n+'-minimal-edge-ribs-support-variant.step')));q.exportStl(str(out/(n+'-minimal-edge-ribs-support-variant.stl')),.025,.1)
 (out/'source-controller-minimal-edge-ribs-support-proof.json').write_text(json.dumps(rows,indent=2))
