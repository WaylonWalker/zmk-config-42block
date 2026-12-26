"""Source Boolean24 uniform +.2mm planar/conic offset analytic section model.
Source original positive tool base polygon has exact R3 arc centers. Offset
normal of vertical walls and 45-degree chamfers; sharp intersections because
source Boolean24 reFillet=false. No original source surfaces used. Independent
owner actual reference QC separately required before case cut.
"""
from source_access_stepped import *
from math import sqrt
def section(w,r,z):
 d=r-3.
 q=w if abs(d)<1e-10 else w.offset2D(d,kind='arc')[0]
 q=q.translate((0,0,z));assert q.isValid();return q
def parallel_tool(p,st=Steps(),mouth=False):
 base=tool(p);w=horizontal_face(base,0).outerWire();d=st.boolean_offset;k=d*(sqrt(2)-1)
 stations=[(-d,1.5+d),(.5+k,1.5+d),(1+k,1+d),(2-k,1+d),(4-k,3+d),(p.depth-2+k,3+d),(p.depth+d,1+k)]
 if mouth:
  # Source Chamfer24 .2 native case mouth edge after Boolean24: exact
  # section equivalent r1.9 at bed z0→r1.7 at z.2. Exterior extension
  # below z0 changes no case material.
  stations=[(-d,1.5+d+2*d),(d,1.5+d)]+stations[1:]
 segments=[]
 for (z,r),(z2,r2) in zip(stations,stations[1:]):
  a=section(w,r,z)
  if abs(r-r2)<1e-10:q=cq.Solid.extrudeLinear(a,[],V(0,0,z2-z))
  else:q=cq.Solid.makeLoft([a,section(w,r2,z2)],True)
  assert q.isValid() and len(q.Solids())==1;segments.append(q)
 q=fuse(segments[0],*segments[1:]);assert q.isValid() and len(q.Solids())==1;return q,stations
if __name__=='__main__':
 out=R/'out';rows=[];allp=[q for q in controls() if q.name!='sketch67']+[Access('sketch73',(127.,-45.),30.,12.,-90.,14.,'right')]
 for p in allp:
  q,ss=parallel_tool(p);r=dict(name=p.name,source='native exact normal offset section equivalent, source Boolean24 offsetAll +.2 reFillet=false, sharp station intersections',stations=ss,valid=q.isValid(),solids=len(q.Solids()),volume_mm3=q.Volume(),marker_overlaps=[fastover(q,marker(k,p.side)) for k in layout()]);print(r,flush=True);cq.exporters.export(q,str(out/(p.name+'-boolean24-parallel-source-tool.step')));q.exportStl(str(out/(p.name+'-boolean24-parallel-source-tool.stl')),.025,.1);rows.append(r);(out/'source-access-parallel-offset-proof.json').write_text(json.dumps(rows,indent=2))
