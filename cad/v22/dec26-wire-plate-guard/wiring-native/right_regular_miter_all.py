"""Replay remaining actual regular right rows on clean native top row stage.
Source sketch miter interim, R1 finish not recovered; source endpoint controls
based independent original analytic axes, explicitly not source FS recovery.
Native original-source contact pattern retained; no electrical isolation claim.
No original mesh or STEP as CAD operand; no mesh repair/component deletion."""
from dataclasses import replace,dataclass
import json
import cadquery as cq
from row_route_native import R,P,Trace,Layout,layout,pts,row_tools,world,sweep,fuse,cut,intersect,fastover,load,marker,V
from source_mouth_relief import relief
@dataclass(frozen=True)
class Ends:
 # Additions beyond the authored six-pitch sketch, independently measured
 # in original analytic source cylinder report. Explicit editable controls.
 middle_outer_reach_extra:float=2.289492811491
 top_outer_reach_extra:float=6.52

def make_tool(row,p=replace(Trace(),transition_mode='right'),lay=Layout(),ends=Ends()):
 path=pts(p,lay,row);e={0:0.,1:ends.middle_outer_reach_extra,2:ends.top_outer_reach_extra}[row];x,y,z=path[-1];path[-1]=(x+e,y,z)
 t=world(sweep(path,p.diameter/2,p.transition_mode),lay);_,bs=row_tools(row,p,lay);m,meta=relief(row,p,lay)
 # Source reference independently verifies no retained mouth web at each row.
 tool=fuse(t,m,*[b for _,_,b in bs]);assert tool.isValid() and len(tool.Solids())==1
 return tool,path,[('trunk',t),('source-analytic-mouth',m)]+[(f'branch-{k}',b) for k,_,b in bs],meta

def tool_guard(tool):
 b=tool.BoundingBox();g=cq.Solid.makeBox(400,250,26,V(-200,-125,2.1));over=fastover(tool,g);marks=[dict(key=i+1,intrusion_mm3=fastover(tool,marker(k,'right'))) for i,k in enumerate(layout())];assert over==0 and b.zmax<2 and max(m['intrusion_mm3'] for m in marks)==0
 return dict(tool_zmin=b.zmin,tool_zmax=b.zmax,exact_tool_overlap_above_z2_1_mm3=over,marker_tool_overlap_mm3=marks)

def main():
 out=R/'out';base=load(out/'right-top-row-miter-integrated.step');body=base;records=[]
 src=json.loads((out/'right-rows-original-mouth-endpoint-probe.json').read_text());source={r['row']:r for r in src};assert all(source[r]['original_material_count_at_web']==0 for r in [0,1]),'source mouth differs; investigate before relieving'
 for row in [1,0]:
  tool,path,parts,meta=make_tool(row);g=tool_guard(tool);cq.exporters.export(tool,str(out/f'right-row-{row}-miter-tool.step'));print('tool',row,path[-1],g['tool_zmax'],flush=True)
  a=cut(body,tool);r=dict(row=row,valid=a.isValid(),solids=len(a.Solids()),removed_mm3=body.Volume()-a.Volume(),source_endpoint_local=path[-1],mouth=meta,**g);print(r,flush=True);records.append(r);(out/'right-all-regular-miter-progress.json').write_text(json.dumps(records,indent=2))
  if not r['valid'] or r['solids']!=1:
   print('combined failed, isolate source feature serially',flush=True)
   sr=[]
   for label,t in parts:
    aa=cut(body,t);q=dict(label=label,valid=aa.isValid(),solids=len(aa.Solids()),removed_mm3=body.Volume()-aa.Volume(),component_volumes=[b.Volume() for b in aa.Solids()]);sr.append(q);print(q,flush=True);(out/f'right-row-{row}-miter-fallback.json').write_text(json.dumps(sr,indent=2))
    if not q['valid'] or q['solids']!=1:raise RuntimeError(q)
    body=aa
   a=body;r['serial_fallback']=sr;r['valid']=a.isValid();r['solids']=len(a.Solids())
  body=a;sp=out/f'right-through-row-{row}-miter.step';stl=out/f'right-through-row-{row}-miter.stl';cq.exporters.export(body,str(sp));body.exportStl(str(stl),.025,.1);print('row checkpoint',row,sp,flush=True)
 # Top source extension separately from immutable source row2 miter checkpoint.
 # Cylinder overlaps authored trunk bore by .1mm, at exact original source axis.
 p=replace(Trace(),transition_mode='right');lay=Layout();x,y,z=pts(p,lay,2)[-1];extra=Ends().top_outer_reach_extra
 extension=world(cq.Solid.makeCylinder(p.diameter/2,extra+.1,V(x-.1,y,z),V(1,0,0)),lay);gg=tool_guard(extension);cq.exporters.export(extension,str(out/'right-top-row-terminal-extension-tool.step'))
 a=cut(body,extension);r=dict(stage='top row source-measured final endpoint extension',source_endpoint_local=[x+extra,y,z],valid=a.isValid(),solids=len(a.Solids()),removed_mm3=body.Volume()-a.Volume(),**gg);records.append(r);print(r,flush=True);(out/'right-all-regular-miter-progress.json').write_text(json.dumps(records,indent=2));assert r['valid'] and r['solids']==1 and r['removed_mm3']>0
 body=a;sp=out/'right-all-regular-miter.step';stl=out/'right-all-regular-miter.stl';cq.exporters.export(body,str(sp));body.exportStl(str(stl),.025,.1);print('all three regular right rows native final',flush=True)
 report=dict(status='right all 3 regular source-axis miter rows, source-measured outboard endpoint controls; not exact R1 finish or electrically isolated netlist',stages=records,final_volume_mm3=body.Volume(),total_new_removed_mm3=base.Volume()-body.Volume());(out/'right-all-regular-miter-proof.json').write_text(json.dumps(report,indent=2))
 # Independent actual native thin upper region over complete affected row XY.
 g=cq.Solid.makeBox(150,75,.15,V(40,0,2.15));av=intersect(base,g).Volume();bv=intersect(body,g).Volume();report.update(actual_upper_guard_z=[2.15,2.30],actual_upper_guard_before_mm3=av,actual_upper_guard_after_mm3=bv,actual_upper_guard_delta_mm3=bv-av);assert abs(bv-av)<1e-5
 (out/'right-all-regular-miter-proof.json').write_text(json.dumps(report,indent=2));print('all-row actual upper guard',av,bv,flush=True)
if __name__=='__main__':main()
