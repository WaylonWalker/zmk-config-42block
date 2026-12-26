"""Source-only native reset retention screening. Regenerate prior local source
via the pinned merged-roof replay first. No production changes or imported mesh.
The editable one-sided cutter and native guard profile are recreated here."""
import argparse,sys
from pathlib import Path
import cadquery as cq
V=cq.Vector
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--prior-stage',type=Path,required=True)
p.add_argument('--prior-native-source-step',type=Path,required=True)
p.add_argument('--output',type=Path,required=True)
a=p.parse_args();a.output.mkdir(parents=True,exist_ok=False)
sys.path.insert(0,str(a.prior_stage.resolve()))
from merged_roof import tool,RAMP_STATIONS
source=cq.importers.importStep(str(a.prior_native_source_step)).val()
ramp_tool=tool(RAMP_STATIONS)
def vol(q):return sum(s.Volume()for s in q.Solids())
def cy(r,z0,z1):return cq.Solid.makeCylinder(r,z1-z0,V(-5,-80.5,z0))
def cone(r0,r1,z0,z1):return cq.Solid.makeCone(r0,r1,z1-z0,V(-5,-80.5,z0))
def native_guard(stations):
 p=[cy(r0,z0,z1)if r0==r1 else cone(r0,r1,z0,z1) for (z0,r0),(z1,r1) in zip(stations,stations[1:])]
 return p[0].fuse(*p[1:]).clean() if len(p)>1 else p[0]
cases={'full05':[(.8,5.625),(4.3,5.625)],'full10':[(.8,6.125),(4.3,6.125)],
 'taper05':[(.8,4.8),(1.2,4.8),(2.0,5.625),(4.3,5.625)],
 'late05':[(.8,4.8),(1.8,4.8),(2.4,5.625),(4.3,5.625)],
 'taper10':[(.8,4.8),(1.55,4.8),(2.9,6.125),(4.3,6.125)],
 'post05':[(.8,4.8),(2.2,4.8),(3.1,5.625),(4.3,5.625)],
 'post10':[(.8,4.8),(2.2,4.8),(3.6,6.125),(4.3,6.125)],
 'post05fast':[(.8,5.0),(2.2,5.0),(2.825,5.625),(4.3,5.625)]}
for name,st in cases.items():
 g=native_guard(st);t=ramp_tool.cut(g).clean();b=source.cut(t).clean()
 assert b.isValid()and len(b.Solids())==1
 b.exportStl(str(a.output/(name+'.stl')),.015,.08,relative=False)
 cq.exporters.export(b,str(a.output/(name+'.step')))
 print(name,'removed_mm3',vol(source)-vol(b),flush=True)
