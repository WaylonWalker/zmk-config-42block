"""Actual native thumb stacked source cut onto separately validated regular-row
native case. True native tools only; original source axes/copy levels used for
parametric source reconstruction, original model never operative. Source miter
interim, logical distinct source cavity overlap documented; no discarded solids.
Protect exact marker and seat z>=3.0, physically validate slicer/terminal later."""
import argparse,json
from pathlib import Path
import cadquery as cq
from row_route_native import R,P,load,cut,intersect,V
from thumb_stacked_native import guard

def main():
 p=argparse.ArgumentParser();p.add_argument('side',choices=['right','left']);p.add_argument('--base',type=Path,required=True);a=p.parse_args();out=R/'out';s=a.side;base=load(a.base);t=load(out/f'{s}-thumb-all-stacked-miter-tool.step');g=guard(t,s);print('tool guard',s,g,flush=True)
 body=cut(base,t);r=dict(stage='combined-stacked-source-thumb',valid=body.isValid(),solids=len(body.Solids()),removed_mm3=base.Volume()-body.Volume(),components=[dict(volume=x.Volume(),center=x.Center().toTuple()) for x in body.Solids()]);stages=[r];print(r,flush=True);(out/f'{s}-thumb-stacked-case-progress.json').write_text(json.dumps(stages,indent=2))
 if not r['valid'] or r['solids']!=1:
  body=base;parts=[('row',out/f'{s}-thumb-row-stacked-miter-tool.step')]+[(f'column-{c}',out/f'{s}-thumb-column-{c}-stacked-miter-tool.step') for c in range(3)]
  for name,path in parts:
   tool=load(path);x=cut(body,tool);r=dict(stage=name,valid=x.isValid(),solids=len(x.Solids()),removed_mm3=body.Volume()-x.Volume(),components=[dict(volume=v.Volume(),center=v.Center().toTuple()) for v in x.Solids()]);stages.append(r);print(r,flush=True);(out/f'{s}-thumb-stacked-case-progress.json').write_text(json.dumps(stages,indent=2));assert r['valid'] and r['solids']==1,r;body=x;cq.exporters.export(body,str(out/f'{s}-thumb-stacked-last-valid-{name}.step'))
 sp=out/f'{s}-regular-thumb-stacked-miter.step';stl=out/f'{s}-regular-thumb-stacked-miter.stl';cq.exporters.export(body,str(sp));body.exportStl(str(stl),.025,.1);rep=dict(side=s,status='source regular+stacked thumb native source-axis miter interim',valid=body.isValid(),solids=len(body.Solids()),removed_mm3=base.Volume()-body.Volume(),final_volume_mm3=body.Volume(),stages=stages,tool_guard=g);(out/f'{s}-regular-thumb-stacked-miter-proof.json').write_text(json.dumps(rep,indent=2));print('native output saved',sp,flush=True)
 b=t.BoundingBox();h=cq.Solid.makeBox(b.xlen+2,b.ylen+2,.15,V(b.xmin-1,b.ymin-1,3.0));av=intersect(base,h).Volume();bv=intersect(body,h).Volume();rep.update(actual_seat_local_guard_z=[3.0,3.15],actual_seat_before_mm3=av,actual_seat_after_mm3=bv,actual_seat_delta_mm3=bv-av);assert abs(bv-av)<1e-5;(out/f'{s}-regular-thumb-stacked-miter-proof.json').write_text(json.dumps(rep,indent=2));print('actual seat guard',av,bv,flush=True)
if __name__=='__main__':main()
