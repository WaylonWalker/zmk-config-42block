"""Actual native source left top row continuation from last valid branch3.
Source gap partial continuation geometry derived before fragment audit; original
near-entry first .25mm retained. Local actual native fragment coverage audited,
never discarded or used as operative geometry. Native raw cut relief then branch1.
"""
import json,cadquery as cq
from row_route_native import R,P,load,cut,fuse,intersect,V
from left_row_route_native import world
from left_regular_miter_all import make_tool,tool_guard
from left_parallel_mouth_relief import tool as partial_mouth

def main():
 out=R/'out';body=load(out/'left-row-2-last-valid-branch-3.step');whole,path,parts=make_tool(2);source=dict(parts);mouth,meta=partial_mouth(2)
 # Actual native cropped diagnostic BRep encompasses source interstitial gap.
 # Identify matching real detached fragment volume, then measure candidate tool
 # coverage. Fragment is NEVER integrated, deleted, or used to build cutter.
 box=world(cq.Solid.makeBox(3,7.4,.5,V(-102,52.4,-.1)));loc=intersect(body,box);bad=cut(loc,source['branch-1']);target=.035356683954346185;near=min(bad.Solids(),key=lambda x:abs(x.Volume()-target));coverage=intersect(near,mouth).Volume();rec=dict(fragment_local_crop_volume_mm3=near.Volume(),global_fragment_volume_mm3=target,source_tool_coverage_mm3=coverage,source_tool=meta);print('native local fragment coverage',rec,flush=True)
 (out/'left-top-parallel-mouth-fragment-coverage.json').write_text(json.dumps(rec,indent=2));assert abs(near.Volume()-target)<1e-7 and abs(coverage-target)<1e-7,(near.Volume(),coverage,target)
 full=fuse(whole,mouth);assert full.isValid() and len(full.Solids())==1;g=tool_guard(full);cq.exporters.export(full,str(out/'left-row-2-miter-with-source-mouth-tool.step'))
 stages=[]
 for label,t in [('source-partial-mouth-continuation',mouth)]+[(name,source[name]) for name in ['branch-1','branch-2','branch-6','branch-5']]:
  a=cut(body,t);r=dict(stage=label,valid=a.isValid(),solids=len(a.Solids()),removed_mm3=body.Volume()-a.Volume(),components=[dict(volume=s.Volume(),center=s.Center().toTuple()) for s in a.Solids()]);stages.append(r);print(r,flush=True);(out/'left-top-source-mouth-serial-progress.json').write_text(json.dumps(stages,indent=2));assert r['valid'] and r['solids']==1,r;body=a
  cq.exporters.export(body,str(out/f'left-top-source-mouth-after-{label}.step'))
 sp=out/'left-top-row-miter-source-mouth.step';stl=out/'left-top-row-miter-source-mouth.stl';cq.exporters.export(body,str(sp));body.exportStl(str(stl),.025,.1);report=dict(status='native source-axis miter interim, explicit source local elbow and partial mouth continuations',stages=stages,valid=True,solids=1,native_remaining_mm3=body.Volume(),fragment_coverage=rec,tool_guard=g)
 (out/'left-top-row-miter-source-mouth-proof.json').write_text(json.dumps(report,indent=2));print('actual left source top native output saved',body.Volume(),flush=True)
 # Actual independent upper slab guard over source row full affected XY.
 base=load(P/'rim-chamfer-proof/left-rim-chamfer-v1.step');b=full.BoundingBox();h=cq.Solid.makeBox(b.xlen+2,b.ylen+2,.15,V(b.xmin-1,b.ymin-1,2.15));v0=intersect(base,h).Volume();v1=intersect(body,h).Volume();report.update(actual_upper_guard_z=[2.15,2.30],actual_upper_before_mm3=v0,actual_upper_after_mm3=v1,actual_upper_delta_mm3=v1-v0);assert abs(v1-v0)<1e-5;(out/'left-top-row-miter-source-mouth-proof.json').write_text(json.dumps(report,indent=2));print('actual upper guard',v0,v1,flush=True)
if __name__=='__main__':main()
