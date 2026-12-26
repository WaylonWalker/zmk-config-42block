"""Native source R1 MID_CAP edge blend feasibility on isolated true Ø2 source
right-angle miter corner; not an actual case modification. Try explicit radius
edits, no centerline smoothing, no mesh repair. Source original feature applies
whole source mid-cap edge blend. Successful partial/smaller alternatives only
candidate, not source R1 claim."""
import cadquery as cq,math,json,itertools
from row_route_native import R,sweep,V
out=R/'out';t=sweep([(-8.,0.,.9),(0.,0.,.9),(0.,8.,.9)],1.,'right');es=[]
for i,e in enumerate(t.Edges()):
 c=e.Center()
 if abs(c.x)<1.1 and abs(c.y)<1.1 and e.geomType()!='LINE':es.append((i,e));print(i,e.geomType(),c.toTuple(),e.Length(),flush=True)
rows=[]
sets=[(tuple(i for i,e in es),[e for i,e in es])]+[((i,),[e]) for i,e in es]+[(tuple(i for i,e in v),[e for i,e in v]) for v in itertools.combinations(es,2)]
for ids,edges in sets:
 for r in [1.,.98,.95,.9,.8,.6,.4,.2,.1]:
  try:
   a=t.fillet(r,edges);valid=a.isValid() and len(a.Solids())==1;rows.append(dict(edge_ids=ids,radius=r,valid=valid,delta_mm3=a.Volume()-t.Volume() if valid else None));print(ids,r,valid,flush=True)
   if valid:cq.exporters.export(a,str(out/f'isolated-source-midcap-{ "-".join(map(str,ids)) }-r{r}.step'));break
  except Exception as e:rows.append(dict(edge_ids=ids,radius=r,valid=False,error=type(e).__name__));print(ids,r,'fail',flush=True)
(out/'native-midcap-radius-probe.json').write_text(json.dumps(rows,indent=2))
