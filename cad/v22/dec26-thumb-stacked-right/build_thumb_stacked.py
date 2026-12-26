"""Portable native thumb stacked feature stage. Use prior source-generated
regular-row native case STEP, never original reference as operand. Explicit
side source stack generation, selected right actual verified case operation.
"""
import argparse,json,sys
from pathlib import Path
import cadquery as cq
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P/'wiring-native'));sys.path.insert(0,str(P))
from thumb_stacked_native import tools,guard,SourceStacks
from row_route_native import load,cut,intersect,V

def main():
 a=argparse.ArgumentParser();a.add_argument('--side',choices=['right','left'],default='right');a.add_argument('--input-native-case',required=True,type=Path);a.add_argument('--out',required=True,type=Path);args=a.parse_args();o=args.out;o.mkdir(parents=True,exist_ok=True);s=args.side;base=load(args.input_native_case);row,cols,t=tools(s);g=guard(t,s);body=cut(base,t);assert body.isValid() and len(body.Solids())==1,(body.isValid(),len(body.Solids()))
 cq.exporters.export(body,str(o/f'{s}-regular-thumb-stacked-miter.step'));body.exportStl(str(o/f'{s}-regular-thumb-stacked-miter.stl'),.025,.1);cq.exporters.export(row,str(o/f'{s}-thumb-row-stacked-miter-tool.step'));cq.exporters.export(t,str(o/f'{s}-thumb-all-stacked-miter-tool.step'))
 for i,x in enumerate(cols):cq.exporters.export(x,str(o/f'{s}-thumb-column-{i}-stacked-miter-tool.step'))
 b=t.BoundingBox();h=cq.Solid.makeBox(b.xlen+2,b.ylen+2,.15,V(b.xmin-1,b.ymin-1,3.0));av=intersect(base,h).Volume();bv=intersect(body,h).Volume();assert abs(av-bv)<1e-5
 report=dict(side=s,valid=body.isValid(),solids=len(body.Solids()),actual_removed_mm3=base.Volume()-body.Volume(),native_final_volume_mm3=body.Volume(),tool_guard=g,actual_seat_guard_z=[3.0,3.15],actual_seat_before_mm3=av,actual_seat_after_mm3=bv,actual_seat_delta_mm3=bv-av,caveat='source-axis sharp miter interim; physical electrical/terminal/installation not certified');(o/'build-report.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()
