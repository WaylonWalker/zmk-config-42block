"""Local actual source left trunk elbow native diagnostics and R1 edge candidates.
No component removed. Crop actual source native lower case at exact detached
fragment station; original geometry is never imported into CAD. Native Fillet12
R1 edge (not centerline) attempt only relevant midcap edges, plus source round
transition as explicitly different geometry diagnostic."""
import math,json
import cadquery as cq
from dataclasses import replace
from left_regular_miter_all import make_tool,Ends
from left_row_route_native import R,P,Layout,LeftTrace,world,pts,sweep,load,V
from row_route_native import cut,intersect

def local(v):
 c,s=math.cos(math.radians(6)),math.sin(math.radians(6));return [v.x*c-v.y*s,v.x*s+v.y*c,v.z]

def main():
 out=R/'out';p=replace(LeftTrace(),transition_mode='right');lay=Layout();tool,path,parts=make_tool(2,p);t=parts[0][1];base=load(P/'rim-chamfer-proof/left-rim-chamfer-v1.step');box=world(cq.Solid.makeBox(2.4,2.4,.7,V(-101.2,50.8,-.1)),lay);b=intersect(base,box);a=cut(b,t);r=dict(base_crop_components=len(b.Solids()),native_after_components=[])
 for q in a.Solids():
  bb=q.BoundingBox();r['native_after_components'].append(dict(volume=q.Volume(),center_local=local(q.Center()),world_bounds=[bb.xmin,bb.ymin,bb.zmin,bb.xmax,bb.ymax,bb.zmax]))
 (out/'left-elbow-native-local-sliver.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
 # Select source miter corner eccentric ellipse midcap edges by native geometry
 # local positions, not tessellation. Full R1 edge set per corner if possible.
 es=[]
 for i,e in enumerate(t.Edges()):
  c=local(e.Center());bb=e.BoundingBox()
  if math.hypot(c[0]+100,c[1]-52)<1.6 and e.geomType()!='LINE':es.append((i,e));print('edge',i,e.geomType(),c,e.Length(),flush=True)
 rows=[]
 candidates=[('round-transition',world(sweep(path,1.,'round'),lay))]
 for name,edges in [('all-relevant',[e for _,e in es])]+[(f'edge-{i}',[e]) for i,e in es]:
  try:
   q=t.fillet(1,edges);print('fillet',name,q.isValid(),len(q.Solids()),flush=True)
   if q.isValid() and len(q.Solids())==1:candidates.append((name,q))
  except Exception as e:print('fillet failure',name,repr(e),flush=True)
 for name,q in candidates:
  aa=cut(b,q);z=dict(name=name,valid=aa.isValid(),components=[dict(volume=s.Volume(),center_local=local(s.Center())) for s in aa.Solids()]);rows.append(z);print(z,flush=True);aa.exportStl(str(out/f'left-elbow-{name}-local.stl'),.025,.1);cq.exporters.export(q,str(out/f'left-elbow-{name}-tool.step'))
 (out/'left-elbow-native-local-fillet-probes.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()
