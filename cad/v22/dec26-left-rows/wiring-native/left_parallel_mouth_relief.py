"""Source-informed native left parallel-channel floor mouth continuation.
Source branch x−101.33/z.8 and trunk x−100/z.9, same Ø2, exact analytical lower
intersection. Preserve first .25mm source entry web evidenced in original left;
only exact source-proven absent continuation toward branch end. Native CAD cut
feature, not deletion of a component, not original R1 exact recovery."""
import math,json,argparse
from dataclasses import dataclass
from pathlib import Path
import cadquery as cq
from left_row_route_native import R,P,Layout,LeftTrace,world,V
from row_route_native import intersect
@dataclass(frozen=True)
class MouthContinuation:
 source_entry_preserve:float=.25

def tool(row,p=MouthContinuation(),trace=LeftTrace(),lay=Layout()):
 xk=-lay.shoulder_gap/2-2*lay.pitch;x1=xk+trace.branch_x;x2=-lay.shoulder_gap/2+trace.trunk_start_from_first-2*lay.pitch;dx=x2-x1;dz=trace.trunk_z-trace.branch_z;r=trace.diameter/2;d=math.hypot(dx,dz);lower=(trace.trunk_z+trace.branch_z)/2-math.sqrt(r*r-(d/2)**2)*dx/d
 y0=row*lay.pitch+lay.middle_stagger+trace.branch_y;y1=y0+trace.branch_length;start=y0+p.source_entry_preserve;assert 0<lower<.2 and start<y1
 s=world(cq.Solid.makeBox(dx,y1-start,lower+.1,V(x1,start,-.1)),lay);assert s.isValid()
 return s,dict(row=row,branch_axis_x=x1,trunk_axis_x=x2,branch_z=trace.branch_z,trunk_z=trace.trunk_z,analytic_lower_intersection_z=lower,source_common_y=[y0,y1],source_entry_preserve_mm=p.source_entry_preserve,explicit_relief_y=[start,y1],method='native dimensioned source-informed mouth continuation, preserves original near-entry web, no component deletion')

def owner_audit(original_step):
 # Original owner BRep used only in independently callable audit, never CAD generation.
 from left_elbow_relief import tool as elbow
 owner=cq.importers.importStep(str(original_step)).solids().vals()[4];assert owner.isValid();results=[]
 for row in [2,1,0]:
  for preserve in [.25,.3,.4,.5]:
   t,m=tool(row,MouthContinuation(preserve));q=intersect(owner,t);v=q.Volume();results.append(dict(kind='partial_mouth',preserve=preserve,original_left_overlap_mm3=v,**m));print('original left overlap',row,preserve,v,flush=True)
   if abs(v)<1e-8:break
  t,m=elbow(row);q=intersect(owner,t);results.append(dict(kind='elbow',original_left_overlap_mm3=q.Volume(),**m));print('original left elbow overlap',row,q.Volume(),flush=True)
  (R/'out/left-original-owner-relief-overlap.json').write_text(json.dumps(results,indent=2))
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--reference-owner-assembly-step',required=True,type=Path);p=a.parse_args();owner_audit(p.reference_owner_assembly_step)
