"""Explicit native relief for source K2 parallel branch/trunk interstitial mouth.
Original reference has no retained web; native Ø2 cylinders intersect just
above floor and leave a detached <.1mm thick fragment. This is a declared
source-informed analytic mouth feature, NOT an inferred copied surface or
mesh deletion. All bounds derive from actual source channel axes and radii.
"""
import math,json
import cadquery as cq
from pathlib import Path
from row_route_native import R,P,Trace,Layout,row_tools,load,cut,intersect,world
V=cq.Vector
def relief(row,p=Trace(),lay=Layout()):
 # Column3, x key local shoulder/2+3*pitch, branch x+6.9
 x=lay.shoulder_gap/2+3*lay.pitch
 x1=x+p.branch_x; x2=lay.shoulder_gap/2+p.trunk_start_from_first+4*lay.pitch
 # x2 is the source transition between ring and pinky (trunk at local x135.2).
 dx=x2-x1; dz=p.trunk_z-p.branch_z
 d=math.hypot(dx,dz);r=p.diameter/2
 assert 0<d<2*r
 h=math.sqrt(r*r-(d/2)**2)
 z_inter=(p.branch_z+p.trunk_z)/2-h*dx/d
 assert z_inter>0 and z_inter<.2
 # Exact common source interval in Y: branch start+6.68, actual length7,
 # trunk spans ring-stagger+14 down to pinky-stagger+14.
 ykey=row*lay.pitch+lay.ring_stagger
 y1=ykey+p.branch_y;y2=y1+p.branch_length
 t1=row*lay.pitch+lay.pinky_stagger+p.behind;t2=row*lay.pitch+lay.ring_stagger+p.behind
 lo=max(y1,t1);hi=min(y2,t2);assert hi>lo
 # Slot only between center axes and below analytic lower intersection,
 # no widening of existing channel radius or other material.
 zfloor=-.1
 s=cq.Solid.makeBox(dx,hi-lo,z_inter-zfloor,V(x1,lo,zfloor));s=world(s,lay)
 assert s.isValid()
 return s,dict(row=row,branch_axis_x=x1,trunk_axis_x=x2,branch_z=p.branch_z,trunk_z=p.trunk_z,radius_mm=r,source_overlap_y=[lo,hi],analytic_lower_intersection_z=z_inter,relief_only_below_z=z_inter,method='explicit mouth bridge cut between exact source axes where original reference shows continuous void; source-informed approximation, not independently recovered FS feature')
def main():
 out=R/'out';body=load(out/'last-valid-branch-1.step')
 trunk,bs=row_tools(2)
 t,meta=relief(2);r=cut(body,t)
 assert r.isValid() and len(r.Solids())==1
 print('relief before K2',body.Volume()-r.Volume(),meta,flush=True)
 cq.exporters.export(t,str(out/'source-top-K2-mouth-relief.step'))
 rows=[];body=r
 for k,col,b in bs:
  if k not in [2,6,5]:continue
  after=cut(body,b);row=dict(key=k,valid=after.isValid(),solids=len(after.Solids()),removed_mm3=body.Volume()-after.Volume(),components=[dict(volume=x.Volume(),valid=x.isValid(),center=x.Center().toTuple()) for x in after.Solids()])
  rows.append(row);print(row,flush=True);(out/'top-row-relief-serial-progress.json').write_text(json.dumps(rows,indent=2))
  if not row['valid'] or row['solids']!=1:
   print('STOP invalid',k,flush=True);return
  body=after
  cq.exporters.export(body,str(out/f'top-row-relief-after-{k}.step'))
 original=load(P/'rim-chamfer-proof/right-rim-chamfer-v1.step')
 guard=cq.Solid.makeBox(400,250,26,V(-200,-125,2.1));g1=intersect(original,guard);g2=intersect(body,guard);add=cut(g2,g1).Volume();rem=cut(g1,g2).Volume();assert max(add,rem)<1e-5
 step=out/'right-top-row-integrated.step';cq.exporters.export(body,str(step));body.exportStl(str(out/'right-top-row-integrated.stl'),.025,.1);assert load(step).isValid()
 report=dict(status='native source top row with explicit analytic mouth relief',relief=meta,stages=rows,valid=True,solids=1,upper_guard_added_mm3=add,upper_guard_removed_mm3=rem,removed_mm3=original.Volume()-body.Volume())
 (out/'top-row-integrated-proof.json').write_text(json.dumps(report,indent=2));print(report,flush=True)
if __name__=='__main__':main()
