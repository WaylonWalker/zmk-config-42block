"""Portable genuine native source left regular row source stage. 3 explicit
source-informed absent-floor continuations, actual source top serial chronology
then combined actual source middle/bottom. Prior native source case required;
never supply original reference CAD. No discarded components."""
import argparse,json,sys
from pathlib import Path
import cadquery as cq
P=Path(__file__).resolve().parent;sys.path[:0]=[str(P/'wiring-native'),str(P)]
from row_route_native import load,cut,intersect,fuse,V
from left_regular_miter_all import make_tool,tool_guard
from left_parallel_mouth_relief import tool as mouth
from left_adjacent_socket_floor_relief import tool as adjacent

def main():
 a=argparse.ArgumentParser();a.add_argument('--input-native-case',required=True,type=Path);a.add_argument('--out',required=True,type=Path);args=a.parse_args();o=args.out;o.mkdir(parents=True,exist_ok=True);base=load(args.input_native_case);body=base;z=[]
 # Reproduce the actual verified top row native serial chronology.
 t,path,parts=make_tool(2);parts=dict(parts);m,md=mouth(2);combined=fuse(t,m);g=tool_guard(combined)
 order=[('source-elbow-floor-continuation',parts['source-elbow-floor-continuation']),('trunk',parts['trunk']),('branch-4',parts['branch-4']),('branch-3',parts['branch-3']),('source-partial-mouth-continuation',m)]+[(name,parts[name]) for name in ['branch-1','branch-2','branch-6','branch-5']]
 for label,tool in order:
  q=cut(body,tool);assert q.isValid() and len(q.Solids())==1,(label,len(q.Solids()));z.append(dict(row=2,stage=label,removed_mm3=body.Volume()-q.Volume()));body=q
 cq.exporters.export(combined,str(o/'left-row-2-source-tool.step'));cq.exporters.export(body,str(o/'left-top-source-regular.step'));body.exportStl(str(o/'left-top-source-regular.stl'),.025,.1)
 for row in [1,0]:
  t,path,parts=make_tool(row);m,md=mouth(row);a,ad=adjacent(row,include_socket_corner=True);tool=fuse(t,m,a);assert tool.isValid() and len(tool.Solids())==1;gg=tool_guard(tool);q=cut(body,tool);assert q.isValid() and len(q.Solids())==1,(row,len(q.Solids()));z.append(dict(row=row,stage='combined-native-source',removed_mm3=body.Volume()-q.Volume(),tool_guard=gg,partial_mouth=md,adjacent_floor=ad));body=q;cq.exporters.export(tool,str(o/f'left-row-{row}-source-tool.step'));cq.exporters.export(body,str(o/f'left-through-row-{row}-source.step'));body.exportStl(str(o/f'left-through-row-{row}-source.stl'),.025,.1)
 cq.exporters.export(body,str(o/'left-all-regular-miter-all-source-floor.step'));body.exportStl(str(o/'left-all-regular-miter-all-source-floor.stl'),.025,.1);h=cq.Solid.makeBox(160,85,.15,V(-195,-5,2.15));av=intersect(base,h).Volume();bv=intersect(body,h).Volume();assert abs(av-bv)<1e-5;(o/'build-report.json').write_text(json.dumps(dict(stage_results=z,valid=True,solids=1,final_volume_mm3=body.Volume(),actual_upper_before_mm3=av,actual_upper_after_mm3=bv,actual_upper_delta_mm3=bv-av,caveat='source-axis sharp miter interim, explicit source-informed absent-floor continuations; no electrical isolation claim'),indent=2))
if __name__=='__main__':main()
