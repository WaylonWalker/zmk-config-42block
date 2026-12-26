"""Actual LEFT middle/bottom native combined source replay with independently
source-defined adjacent previous-row socket lower floor continuation. No deleted
components. Actual source local fragment coverage optional proof, original source
owner samples 1421 each absent in explicit source geometry candidate bounds.
"""
import json,cadquery as cq
from row_route_native import R,P,load,cut,intersect,fuse,V
from left_row_route_native import world
from left_regular_miter_all import make_tool,tool_guard
from left_parallel_mouth_relief import tool as mouth
from left_adjacent_socket_floor_relief import tool as adjacent

def main():
 out=R/'out';source=json.loads((out/'left-adjacent-socket-floor-relief-corner-original-audit.json').read_text());assert all(r['material_count']==0 and r['odd_count']==0 for r in source)
 # Independent actual local fragment coverage; native source tool built before
 # diagnosing fragment. Never delete or use component as a cutter.
 pre=load(out/'left-row-1-source-mouth-last-valid-source-elbow-floor-continuation.step');tt,_,parts=make_tool(1);tr=dict(parts)['trunk'];box=world(cq.Solid.makeBox(2.2,2.4,.35,V(-139,31,-.1)));local=intersect(pre,box);d=cut(local,tr);target=.0013966125031274037;small=min(d.Solids(),key=lambda q:abs(q.Volume()-target));a,m=adjacent(1,include_socket_corner=True);cover=intersect(small,a).Volume();q=dict(local_fragment_mm3=small.Volume(),global_fragment_mm3=target,native_source_tool_coverage_mm3=cover,source_geometry=m);print('actual fragment coverage',q,flush=True);(out/'left-adjacent-socket-floor-continuation-corner-coverage.json').write_text(json.dumps(q,indent=2));assert abs(small.Volume()-target)<1e-7 and abs(cover-target)<1e-7,(small.Volume(),cover,target)
 base=load(out/'left-top-row-miter-source-mouth.step');body=base;records=[]
 for row in [1,0]:
  t,path,parts=make_tool(row);m,md=mouth(row);a,ad=adjacent(row,include_socket_corner=True);tool=fuse(t,m,a);assert tool.isValid() and len(tool.Solids())==1;g=tool_guard(tool);cq.exporters.export(tool,str(out/f'left-row-{row}-miter-all-source-floor-tool.step'));print('actual source row tool',row,path[0],path[-1],flush=True)
  b=cut(body,tool);r=dict(row=row,valid=b.isValid(),solids=len(b.Solids()),removed_mm3=body.Volume()-b.Volume(),components=[dict(volume=x.Volume(),center=x.Center().toTuple()) for x in b.Solids()],partial_mouth=md,adjacent_floor=ad,tool_guard=g);records.append(r);print(r,flush=True);(out/'left-remaining-all-source-floor-progress.json').write_text(json.dumps(records,indent=2));assert r['valid'] and r['solids']==1,r;body=b
  sp=out/f'left-through-row-{row}-miter-all-source-floor.step';stl=out/f'left-through-row-{row}-miter-all-source-floor.stl';cq.exporters.export(body,str(sp));body.exportStl(str(stl),.025,.1);print('row native checkpoint',row,flush=True)
 sp=out/'left-all-regular-miter-all-source-floor.step';stl=out/'left-all-regular-miter-all-source-floor.stl';cq.exporters.export(body,str(sp));body.exportStl(str(stl),.025,.1);report=dict(status='left all 3 native regular source-axis miter rows with explicit source-informed floor continuations, no electrical isolation or exact R1 finish claim',stages=records,final_volume_mm3=body.Volume(),new_removed_mm3=base.Volume()-body.Volume());(out/'left-all-regular-miter-all-source-floor-proof.json').write_text(json.dumps(report,indent=2))
 original=load(P/'rim-chamfer-proof/left-rim-chamfer-v1.step');h=cq.Solid.makeBox(160,85,.15,V(-195,-5,2.15));av=intersect(original,h).Volume();bv=intersect(body,h).Volume();report.update(actual_upper_guard_before_mm3=av,actual_upper_guard_after_mm3=bv,actual_upper_guard_delta_mm3=bv-av);assert abs(bv-av)<1e-5;(out/'left-all-regular-miter-all-source-floor-proof.json').write_text(json.dumps(report,indent=2));print('actual upper guard',av,bv,flush=True)
if __name__=='__main__':main()
