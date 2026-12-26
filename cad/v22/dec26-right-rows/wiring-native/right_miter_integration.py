"""Source-axis native sharp miter stage, interim (source R1 final finish absent).
Honest direct full case integration. Original geometry not an operand; endpoint
extensions unresolved. Analytic K2 mouth retained, source-informed feature.
Exact low tool guard and native actual thin exclusive-Z guard. Native union
and one raw cut first, serial source replay only if combined cut fails."""
import json
from dataclasses import replace
import cadquery as cq
from row_route_native import R,P,Trace,Layout,layout,row_tools,fuse,cut,intersect,fastover,load,placing,marker,V
from source_mouth_relief import relief

def main():
 out=R/'out';p=replace(Trace(),transition_mode='right');base=load(P/'rim-chamfer-proof/right-rim-chamfer-v1.step');trunk,bs=row_tools(2,p);mouth,meta=relief(2,p)
 parts=[('trunk',trunk),('source-analytic-mouth',mouth)]+[(f'branch-{k}',b) for k,_,b in bs]
 tool=fuse(trunk,mouth,*[b for _,_,b in bs]);assert tool.isValid() and len(tool.Solids())==1;T=tool.BoundingBox()
 guard=cq.Solid.makeBox(400,250,26,V(-200,-125,2.1));guard_hit=fastover(tool,guard);assert guard_hit==0 and T.zmax<2.0
 marks=[dict(key=i+1,intrusion_mm3=fastover(tool,marker(k,'right'))) for i,k in enumerate(layout())];assert max(v['intrusion_mm3'] for v in marks)==0
 cq.exporters.export(tool,str(out/'right-top-row-miter-tool.step'));print('tool eligible',T.zmin,T.zmax,'protected guard',guard_hit,'marker guards',len(marks),flush=True)
 stages=[];body=cut(base,tool);initial=dict(label='combined-native-tool',valid=body.isValid(),solids=len(body.Solids()),removed_mm3=base.Volume()-body.Volume());stages.append(initial);print(initial,flush=True)
 if not initial['valid'] or initial['solids']!=1:
  body=base
  for label,t in parts:
   s=cut(body,t);r=dict(label=label,valid=s.isValid(),solids=len(s.Solids()),removed_mm3=body.Volume()-s.Volume());stages.append(r);print(r,flush=True)
   (out/'right-top-row-miter-progress.json').write_text(json.dumps(stages,indent=2))
   if not r['valid'] or r['solids']!=1:raise RuntimeError(r)
   body=s
 sp=out/'right-top-row-miter-integrated.step';stl=out/'right-top-row-miter-integrated.stl';cq.exporters.export(body,str(sp));body.exportStl(str(stl),.025,.1)
 report=dict(status='interim exact source-axis miter native BRep; NOT source R1 fillet or complete actual endpoint trim',stages=stages,valid=body.isValid(),solids=len(body.Solids()),native_remaining_mm3=body.Volume(),native_removed_mm3=base.Volume()-body.Volume(),tool_zmin=T.zmin,tool_zmax=T.zmax,exact_tool_overlap_above_z2_1_mm3=guard_hit,all_markers_tool_overlap_mm3=marks,analytic_mouth=meta)
 (out/'right-top-row-miter-proof.json').write_text(json.dumps(report,indent=2));print('native output saved',report,flush=True)
 # Independent actual BRep thin slab exactly above all tools, bounded to affected XY.
 # Export is already saved, no need to delay raw audits while this runs.
 b=tool.BoundingBox();m=1;g=cq.Solid.makeBox(b.xlen+2*m,b.ylen+2*m,.15,V(b.xmin-m,b.ymin-m,2.15));a=intersect(base,g);z=intersect(body,g);av=a.Volume();zv=z.Volume();report.update(actual_upper_local_guard_z=[2.15,2.30],actual_upper_guard_before_mm3=av,actual_upper_guard_after_mm3=zv,actual_upper_local_guard_delta_mm3=zv-av)
 assert abs(zv-av)<1e-5,(av,zv)
 (out/'right-top-row-miter-proof.json').write_text(json.dumps(report,indent=2));print('actual local upper guard',av,zv,flush=True)
if __name__=='__main__':main()
