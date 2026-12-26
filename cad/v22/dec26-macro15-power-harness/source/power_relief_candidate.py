"""Local native underside-open power raceway candidate after actual assembled
wire witness found material around reset bypass and front switch rise.
Never uses a mesh or original donor as a cutter; independent 45deg prismatic
or ruled swept native profiles. Actual case integration is separately gated.
"""
from pathlib import Path
import sys,json,math,numpy as np,cadquery as cq
sys.path[:0]=['.'];from narrow_merged import valid,overlap,bbox,intersect,cut,roof_prism,mounts,Narrow,cylinder
from full_depth_routing import path
V=cq.Vector;D=Path('power-harness/v2');R=Path('..');M=Path('narrow-merged');C=M/'complete';P=M/'original-plate-recess-successor';ld=lambda p:cq.importers.importStep(str(p)).val()
def roof_sweep(points,radius,width,depth):
 w=path(points,radius);d=V(*points[1])-V(*points[0]);d=d.normalized();n=V(-d.y,d.x,0);a=V(*points[0]);half=width/2;rise=depth-half
 p=[a-n*half+V(0,0,-.1),a+n*half+V(0,0,-.1),a+n*half+V(0,0,rise),a+V(0,0,depth),a-n*half+V(0,0,rise)]
 return valid(cq.Solid.sweep(cq.Wire.makePolygon(p,close=True),[],w,makeSolid=True,isFrenet=False),'native continuous peaked wire raceway')
def switch_ramp():
 # Low source channel joins upper source switch cavity. 45deg roof cross
 # section with longitudinal incline and constant high section. No hidden
 # flat ceiling or enclosed pockets; body cavity endpoints remain source.
 def section(x,y,w,h):
  k=w/2;return cq.Wire.makePolygon([V(x,y-k,-.1),V(x,y+k,-.1),V(x,y+k,h-k),V(x,y,h),V(x,y-k,h-k)],close=True)
 ss=[(22.5,-75.5,3.2,2.2),(27.5,-75.4,3.2,5.9),(31.5,-76.5,3.2,5.9)]
 parts=[valid(cq.Solid.makeLoft([section(*a),section(*b)],ruled=True),'native switch ramp segment')for a,b in zip(ss,ss[1:])]
 return valid(parts[0].fuse(parts[1]).clean(),'native switch ramp')
def build():
 b=roof_sweep([(-15,-75.5,0),(-11,-75.5,0),(-8.5,-73.5,0),(1.5,-73.5,0),(5.5,-75.5,0),(10,-75.5,0)],2.5,2.5,2.0)
 e=roof_sweep([(-10.45,-67.8,0),(-10.45,-71.2,0),(-7.5,-73.0,0),(-4.5,-73.0,0)],2.0,2.0,2.5)
 r=switch_ramp();return {'reset-bypass':b,'battery-positive-exit':e,'switch-rise':r}
if __name__=='__main__':
 tools=build();print('tools',{k:(q.isValid(),q.Volume(),bbox(q))for k,q in tools.items()},flush=True)
 for n,q in tools.items():cq.exporters.export(q,str(D/f'{n}-native-tool.step'));q.exportStl(str(D/f'{n}-native-tool.stl'),.025,.1)
 g=cq.Compound.makeCompound(list(tools.values()));guards={'pack':ld(C/'measured-pack-REVIEW.step'),'pack-guard':ld(C/'measured-clearance-REVIEW.step'),'door':ld(P/'battery-door.step'),'cover':ld(P/'bottom-cover.step'),'M4':ld(P/'all-five-common-SHCS.step'),'reset-holder':ld(C/'reset_holder-positive-REVIEW.step'),'power-holder':ld(C/'power_holder-positive-REVIEW.step'),'nrf-holder':ld(D.parent/'macro-nrf-holder.step')}
 # positive raceway volume may overlap already empty native hardware cavity;
 # only material to remove is tested separately below.
 rep={'scope':'separate native candidate tool geometry, body not mutated','tool_volumes':{k:q.Volume()for k,q in tools.items()},'full_tool_hardware_overlaps':{k:overlap(g,q)for k,q in guards.items()}}
 print(rep,flush=True);(D/'candidate-relief-tool-audit.json').write_text(json.dumps(rep,indent=2))
 crop=ld(D/'native-body-front-crop.step');actual={k:intersect(crop,q)for k,q in tools.items()};rep['actual_removed_volume']={k:q.Volume()for k,q in actual.items()};rep['actual_removed_hardware_guard_overlap']={k:sum(overlap(v,q)for v in actual.values())for k,q in guards.items()};print('actual cut candidate',rep['actual_removed_volume'],rep['actual_removed_hardware_guard_overlap'],flush=True)
 wires={n:ld(D/f'{n}-guard.step')for n in ['battery-positive-feed','switch-positive-return','battery-negative-direct']};
 voids=list(tools.values());s=cq.Compound.makeCompound(voids);rep['residual_wire_actual_material_after_proposed_cut']={}
 for n,q in wires.items():
  intr=intersect(q,crop);rem=cut(intr,*voids);rep['residual_wire_actual_material_after_proposed_cut'][n]=rem.Volume();print('residual',n,rem.Volume(),flush=True)
  if rem.Volume()>1e-6:
   print('local residual',[(s.Volume(),bbox(s))for s in rem.Solids()],flush=True);cq.exporters.export(rem,str(D/f'{n}-residual-material.step'))
 (D/'candidate-relief-tool-audit.json').write_text(json.dumps(rep,indent=2))
