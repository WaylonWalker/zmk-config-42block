from u_guard import *
from center_return_native import pts
for row in [0,1,2]:
 s=u_tool(row);P=pts(row);print('row',row,'faces',len(s.Faces()),'edges',len(s.Edges()),flush=True)
 chosen=[]
 for i,e in enumerate(s.Edges()):
  c=e.Center();a=e.BoundingBox();ds=[(c-V(*p)).Length for p in P[1:-1]];near=min(ds)
  if near<1.5:
   print('eligible',i,e.geomType(),round(e.Length(),6),'nearest corner',ds.index(near),near,'bbox',[round(x,5) for x in [a.xmin,a.xmax,a.ymin,a.ymax,a.zmin,a.zmax]],flush=True)
   if e.geomType() in ['ELLIPSE','BSPLINE','CIRCLE'] and near<.15:chosen.append((ds.index(near),e))
 print('selected analytic midcap candidates',[(x,e.geomType(),e.Length()) for x,e in chosen],flush=True)
 try:
  assert len(chosen)==4
  r=s.fillet(1.,[e for x,e in chosen]);assert valid(r);print('SOURCE EXACT R1 EXECUTED',row,r.Volume(),flush=True);cq.exporters.export(r,str(O/f'row-{row}-u-source-r1.step'))
 except Exception as e:print('source R1 blocked',row,repr(e),flush=True)
