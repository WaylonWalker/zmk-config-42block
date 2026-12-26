"""Actual native power holder/grip in native center pocket. Purchased switch is
explicitly source-pocket-constrained placeholder; no OEM part claim.
"""
from pathlib import Path
from power_holder import *
from mesh_audit import mesh_audit
def overlaps(a,b):return a.intersect(b).Volume()
def main():
 out=Path('out');out.mkdir(exist_ok=True)
 h=cq.importers.importStep('holder-native.step').val(); gr=cq.importers.importStep('grip-native.step').val()
 assert h.isValid() and gr.isValid()
 hp=Holder();sw=Switch();gp=Grip()
 tool=cq.importers.importStep('../center-power/power-v2-True.step').val()
 center=cq.importers.importStep('../center-roof-orientation/out/center-transverse.step').val()
 local_tool=tool.rotate((0,0,0),(1,0,0),90)
 outside=h.cut(local_tool).Volume()
 hworld=installed(h)
 report={'status':'NATIVE HOLDER AND TRACTION ACTUATOR + DIMENSIONED SWITCH ENVELOPE; physical part not confirmed',
         'holder':asdict(hp),'switch_placeholder':asdict(sw),'grip':asdict(gp),
         'world_datum_mm':[0,-48,6],'holder_outside_native_cutter_mm3':outside,'holder_center_overlap_mm3':overlaps(hworld,center),
         'travel_half_mm':sw.travel_half,'stem_nominal_engagement_mm':min(gp.socket_depth,gp.grip_base_local_z-(sw.front_z-sw.stem_length)),'travel_samples':[]}
 for x in [-1,-.75,-.5,-.25,0,.25,.5,.75,1]:
   body,stem,*pins=switch_parts(sw,x)
   g=grip_in_holder(gr,gp,x)
   row=dict(x_mm=x,holder_body=overlaps(h,body),holder_stem=overlaps(h,stem),holder_grip=overlaps(h,g),grip_stem=overlaps(g,stem),grip_body=overlaps(g,body),holder_pins=[overlaps(h,p) for p in pins],
            actual_center_grip=overlaps(center,installed(g)),actual_center_body=overlaps(center,installed(body)),actual_center_stem=overlaps(center,installed(stem)))
   report['travel_samples'].append(row);print('travel',row,flush=True)
 # Initial holder insertion from outside, sample rather than certify continuous.
 report['holder_axial_insertion_samples']=[]
 for dz in [-14,-12,-10,-8,-6,-4,-2,-1,0]:
   s=installed(h.translate((0,0,dz)));v=overlaps(center,s)
   report['holder_axial_insertion_samples'].append(dict(local_axial_offset_mm=dz,overlap_mm3=v));print('holder entry',dz,v,flush=True)
 report['switch_rear_insertion_samples']=[]
 for dz in [10,8,6,4,3,2,1,0]:
   vals=[overlaps(h,s.translate((0,0,dz))) for s in switch_parts(sw)]
   report['switch_rear_insertion_samples'].append(dict(offset_mm=dz,holder_overlap_mm3=vals));print('switch entry',dz,vals,flush=True)
 # Raw native holder and actuator STL audit, no cleanup.
 for name,s in [('holder',h),('grip',gr)]:
   step=out/f'{name}-local.step';cq.exporters.export(s,str(step))
   for tol,ang in [(.025,.1),(.04,.15),(.015,.08)]:
     r=cq.importers.importStep(str(step)).val();path=out/f'{name}-RAW-PRINT-CANDIDATE.stl';cq.exporters.export(r,str(path),tolerance=tol,angularTolerance=ang)
     m=mesh_audit(path)
     if m['topology_pass']:break
   report[name+'_raw_mesh']=m;print(name,m,flush=True)
 # Actual installed separate model files for configurator assembly.
 body,stem,*pins=switch_parts(sw,0);g=grip_in_holder(gr,gp,0)
 parts={'power-holder-installed':hworld,'power-grip-installed':installed(g),'power-switch-body-envelope':installed(body),'power-switch-stem-envelope':installed(stem)}
 for i,t in enumerate(pins):parts[f'power-switch-pin-envelope-{i+1}']=installed(t)
 for name,s in parts.items():
   cq.exporters.export(s,str(out/(name+'.step')))
   cq.exporters.export(s,str(out/(name+'.stl')),tolerance=.025,angularTolerance=.1)
 cq.exporters.export(cq.Compound.makeCompound(list(parts.values())),str(out/'power-assembly-installed.step'))
 report['limitations']=['No exact positive original holder STEP; source-native dimensions and feature reconstruction, exact edge assignments not all confirmed','Purchased switch dimensions and travel unknown; envelope only, pin pitch and length illustrative from old review','No verified retention force, physical insertion, electrical behavior or actual printer fit','Square grip socket nominal1.25 with intentional +.1 total clearance; source grooves reconstructed using mirrored 180deg pattern, not claimed exact','No M4 fastener appears in original holder source; source-style holder fit/retention not certified']
 (out/'power-assembly-audit.json').write_text(json.dumps(report,indent=2));print('DONE',flush=True)
if __name__=='__main__':main()
