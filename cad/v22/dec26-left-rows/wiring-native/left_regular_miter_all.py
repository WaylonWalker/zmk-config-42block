"""Actual left regular source-axis miter rows. Explicit source-informed terminal
controls: outboard original analytic cylinder end x−160, inner connection to
source Sketch47 U endpoint x−59.2 (original left seam mouth at x−60.05). This is
not recovered exact FS terminal feature, and original R1 fillet remains absent.
No right mouth relief copied: original left near-floor source web partly retained.
Explicit source-chord floor continuation removes source-proven absent tiny
elbow fragment; .075mm declared allowance, fully sampled original reference.
Native raw combined and serial diagnostics only; no discarded CAD components.
"""
from dataclasses import dataclass,replace
import json
import cadquery as cq
from left_row_route_native import LeftTrace,Layout,pts,row_tools,world,sweep,fastover,load,placing,marker,layout,V,R,P
from row_route_native import fuse,cut,intersect
@dataclass(frozen=True)
class Ends:
 outboard_terminal_x:float=-160.
 # Exact source Sketch47 U nominal left endpoint local x−59.2. Extend left
 # source sketch authored start −62 to that axis to reproduce seam opening.
 inner_terminal_x:float=-59.2

def make_tool(row,p=replace(LeftTrace(),transition_mode='right'),lay=Layout(),ends=Ends()):
 path=pts(p,lay,row);_,y,z=path[0];path[0]=(ends.inner_terminal_x,y,z);_,y,z=path[-1];path[-1]=(ends.outboard_terminal_x,y,z);t=world(sweep(path,p.diameter/2,p.transition_mode),lay);_,bs=row_tools(row,p,lay);from left_elbow_relief import tool as floor_tool
 relief,metadata=floor_tool(row,trace=p,lay=lay);tool=fuse(t,relief,*[b for _,_,b in bs]);assert tool.isValid() and len(tool.Solids())==1
 return tool,path,[('source-elbow-floor-continuation',relief),('trunk',t)]+[(f'branch-{k}',b) for k,_,b in bs]

def tool_guard(tool):
 b=tool.BoundingBox();g=cq.Solid.makeBox(400,250,26,V(-200,-125,2.1));hit=fastover(tool,g);m=[dict(key=i+1,intrusion_mm3=fastover(tool,marker(k,'left'))) for i,k in enumerate(layout())];assert hit==0 and b.zmax<2 and max(r['intrusion_mm3'] for r in m)==0
 return dict(tool_zmin=b.zmin,tool_zmax=b.zmax,exact_tool_overlap_above_z2_1_mm3=hit,marker_tool_overlap_mm3=m)

def main():
 out=R/'out';base=load(P/'rim-chamfer-proof/left-rim-chamfer-v1.step');body=base;records=[]
 source=json.loads((out/'left-elbow-floor-relief-source-audit.json').read_text());assert all(r['material_count']==0 for r in source['rows'])
 for row in [2,1,0]:
  tool,path,parts=make_tool(row);g=tool_guard(tool);cq.exporters.export(tool,str(out/f'left-row-{row}-miter-tool.step'));print('tool',row,path[0],path[-1],g['tool_zmax'],flush=True)
  a=cut(body,tool);r=dict(row=row,valid=a.isValid(),solids=len(a.Solids()),removed_mm3=body.Volume()-a.Volume(),source_endpoint_local=[path[0],path[-1]],source_elbow_floor_continuation=__import__('left_elbow_relief').tool(row)[1],**g);records.append(r);print(r,flush=True);(out/'left-all-regular-miter-progress.json').write_text(json.dumps(records,indent=2))
  if not r['valid'] or r['solids']!=1:
   print('combined failed, isolate native source feature without deleting components',flush=True);sr=[]
   for label,t in parts:
    aa=cut(body,t);q=dict(label=label,valid=aa.isValid(),solids=len(aa.Solids()),removed_mm3=body.Volume()-aa.Volume(),components=[dict(volume_mm3=b.Volume(),centre=b.Center().toTuple()) for b in aa.Solids()]);sr.append(q);print(q,flush=True);(out/f'left-row-{row}-miter-fallback.json').write_text(json.dumps(sr,indent=2))
    if not q['valid'] or q['solids']!=1:raise RuntimeError(q)
    body=aa
    cq.exporters.export(body,str(out/f'left-row-{row}-last-valid-{label}.step'))
   a=body;r['serial_fallback']=sr;r['valid']=a.isValid();r['solids']=len(a.Solids())
  body=a;sp=out/f'left-through-row-{row}-miter.step';stl=out/f'left-through-row-{row}-miter.stl';cq.exporters.export(body,str(sp));body.exportStl(str(stl),.025,.1);print('row checkpoint',row,sp,flush=True)
 sp=out/'left-all-regular-miter.step';stl=out/'left-all-regular-miter.stl';cq.exporters.export(body,str(sp));body.exportStl(str(stl),.025,.1)
 report=dict(status='left three regular rows source-axis sharp miter, explicit source-informed terminal controls; no electrical isolation claim; original R1 finish not recovered',stages=records,final_volume_mm3=body.Volume(),total_removed_mm3=base.Volume()-body.Volume());(out/'left-all-regular-miter-proof.json').write_text(json.dumps(report,indent=2))
 g=cq.Solid.makeBox(150,75,.15,V(-190,0,2.15));av=intersect(base,g).Volume();bv=intersect(body,g).Volume();report.update(actual_upper_guard_z=[2.15,2.30],actual_upper_guard_before_mm3=av,actual_upper_guard_after_mm3=bv,actual_upper_guard_delta_mm3=bv-av);assert abs(bv-av)<1e-5
 (out/'left-all-regular-miter-proof.json').write_text(json.dumps(report,indent=2));print('all-left actual upper guard',av,bv,flush=True)
if __name__=='__main__':main()
