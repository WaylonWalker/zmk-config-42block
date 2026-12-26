#!/usr/bin/env python3
"""Isolated local reset-pocket neighboring material screen, NOT strength proof."""
import cadquery as cq,json,argparse
from pathlib import Path
V=cq.Vector
p=argparse.ArgumentParser(description=__doc__);p.add_argument('before',type=Path);p.add_argument('after',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
source=cq.importers.importStep(str(a.before)).val()
after=cq.importers.importStep(str(a.after)).val();d=source.cut(after).clean()
def vol(q):return sum(s.Volume()for s in q.Solids())
def cylinder(r,z0,z1):return cq.Solid.makeCylinder(r,z1-z0,V(-5,-80.5,z0))
rows=[]
for lo,hi,ri in [(0,.7,6.125),(.7,1.2,5.8),(1.2,2.2,5.125),(2.2,3.1,5.125),(3.1,4.3,5.125),(4.3,8,5.125),(8,11,4.125)]:
 for thickness in [.5,1.]:
  shell=cylinder(ri+thickness,lo,hi).cut(cylinder(ri,lo,hi));before=vol(source.intersect(shell));delta=vol(d.intersect(shell));rows.append({'z_mm':[lo,hi],'reference_inner_radius_mm':ri,'radial_probe_thickness_mm':thickness,'material_before_mm3':before,'removed_mm3':delta,'removed_fraction':delta/before if before else None})
 print(rows[-2:],flush=True)
a.output.write_text(json.dumps(rows,indent=2)+'\n')
