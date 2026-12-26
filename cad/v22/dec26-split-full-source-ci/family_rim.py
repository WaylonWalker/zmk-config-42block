"""Native source Chamfer29 equal-offset 1mm inner cap-well rim per family.
Cut operands are team-generated native BReps; no original imports.
"""
from family import *
from family_proof import cut,common,valid,export
from cap_well_round import profile
from pathlib import Path
from dataclasses import dataclass,asdict
import cadquery as cq
@dataclass(frozen=True)
class Rim:
    top_z:float=23
    chamfer_mm:float=1.
def build_rim(name,p=Rim(),lp=Layout(),wp=Well()):
 f=resolve(name);g,r=profile(wp,None if f.name=='original42' else build_layout(f,lp),f.outward_offset_mm)
 w=g.outerWire();ws=w.offset2D(p.chamfer_mm,'arc');assert len(ws)==1
 u=ws[0];a=g.Area();b=cq.Face.makeFromWires(u).Area();assert b>a and len(w.Edges())==len(u.Edges())
 t=cq.Solid.makeLoft([w.translate((0,0,p.top_z-p.chamfer_mm)),u.translate((0,0,p.top_z))],ruled=True)
 assert valid(t)
 return t,dict(params=asdict(p),profile_edges=len(w.Edges()),base_area_mm2=a,top_area_mm2=b)
def main(name,mode='joined'):
 out=Path('proof' if mode=='joined' else 'split-proof')/name
 t,meta=build_rim(name);reports=[]
 if mode=='split':t=split_native_transform(t,name);meta['placement']='rigid inverse yaw and shoulder translation'
 for hand in ['left','right']:
  file=out/(hand+'-representative.step')
  assert file.exists(),file
  s=cq.importers.importStep(str(file)).solids().val();assert valid(s)
  tool=t if hand=='right' else t.mirror('YZ')
  a=cut(s,tool);assert valid(a)
  g=cq.Solid.makeBox(500,300,22.9,V(-250,-150,-1))
  before,after=common(s,g),common(a,g)
  add,rem=cut(after,before).Volume(),cut(before,after).Volume()
  assert max(add,rem)<1e-5,'rim changed lower geometry'
  delta=s.Volume()-a.Volume();assert delta>0
  r=dict(hand=hand,valid=a.isValid(),solids=len(a.Solids()),removed_mm3=delta,below_z21_9_added_mm3=add,below_z21_9_removed_mm3=rem)
  reports.append(r);print(name,mode,r,flush=True)
  export(a,out/(hand+'-representative-rim'))
 (out/'native-rim-proof.json').write_text(json.dumps(dict(preset=name,mode=mode,source_feature='Chamfer29 original 1mm equal-offset',rim=meta,rows=reports),indent=2))
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('name',choices=list(dict.fromkeys([*PRESETS,*SPLIT_PRESETS])));p.add_argument('--mode',choices=['joined','split'],default='joined');a=p.parse_args();main(a.name,a.mode)
