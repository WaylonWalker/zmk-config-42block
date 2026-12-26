"""Portable native stage: requires the prior source-generated native right
rim/case STEP (NEVER original Onshape reference geometry). Mirrors audited
order: top nominal, middle measured, bottom nominal, top endpoint extension.
Generated binaries emitted solely under caller-selected output directory."""
import argparse,json,sys
from pathlib import Path
from dataclasses import replace
import cadquery as cq
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P/'wiring-native'));sys.path.insert(0,str(P))
from right_regular_miter_all import make_tool,tool_guard,Ends
from row_route_native import load,cut,world,pts,Trace,Layout,V

def main():
 a=argparse.ArgumentParser();a.add_argument('--input-native-case',required=True,type=Path);a.add_argument('--out',required=True,type=Path);a.add_argument('--stop-after-row',type=int,choices=[2,1,0],default=0);args=a.parse_args();o=args.out;o.mkdir(parents=True,exist_ok=True);body=load(args.input_native_case);records=[]
 for row in [2,1,0]:
  tool,path,_,meta=make_tool(row,ends=replace(Ends(),top_outer_reach_extra=0.) if row==2 else Ends());g=tool_guard(tool);new=cut(body,tool);assert new.isValid() and len(new.Solids())==1,(row,len(new.Solids()));records.append(dict(row=row,removed_mm3=body.Volume()-new.Volume(),source_endpoint_local=path[-1],mouth=meta,**g));body=new;cq.exporters.export(body,str(o/f'right-through-row-{row}-miter.step'));cq.exporters.export(tool,str(o/f'right-row-{row}-miter-tool.step'));body.exportStl(str(o/f'right-through-row-{row}-miter.stl'),.025,.1)
  if row==args.stop_after_row:break
 if args.stop_after_row==0:
  p=replace(Trace(),transition_mode='right');lay=Layout();x,y,z=pts(p,lay,2)[-1];extra=Ends().top_outer_reach_extra;t=world(cq.Solid.makeCylinder(p.diameter/2,extra+.1,V(x-.1,y,z),V(1,0,0)),lay);g=tool_guard(t);new=cut(body,t);assert new.isValid() and len(new.Solids())==1;records.append(dict(stage='source-measured top endpoint extension',endpoint=[x+extra,y,z],removed_mm3=body.Volume()-new.Volume(),**g));body=new;cq.exporters.export(t,str(o/'right-top-row-terminal-extension-tool.step'));cq.exporters.export(body,str(o/'right-all-regular-miter.step'));body.exportStl(str(o/'right-all-regular-miter.stl'),.025,.1)
 (o/'build-report.json').write_text(json.dumps(dict(stage_results=records,valid=body.isValid(),solids=len(body.Solids()),final_volume_mm3=body.Volume(),caveat='native source-axis interim miter; no electrical isolation, no original R1 final edge blend'),indent=2))
if __name__=='__main__':main()
