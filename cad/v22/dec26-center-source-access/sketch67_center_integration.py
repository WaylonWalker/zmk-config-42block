"""Actual separate center source access successor: source-native analytic
Sketch67 tool reproduces author 2mm neck, .5 lip, .2 offset, .2 final chamfer.
Only current native stock/body operative; old baseline preserved.
"""
from pathlib import Path
import sys,json,cadquery as cq,math
R=Path('..');O=Path('out');P=R/'porta-geometry';W=P/'wiring-native';sys.path[:0]=[str((P/'lower-v9a').resolve()),str((R/'center-regular-u').resolve()),str(W.resolve())];from serial_ops import cut,intersect
from mesh_audit import mesh_audit
from row_route_native import layout,marker
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
V=cq.Vector
def ld(p):return cq.importers.importStep(str(p)).val()
def ov(a,b):
 x,y=a.BoundingBox(),b.BoundingBox()
 if x.xmin>=y.xmax or x.xmax<=y.xmin or x.ymin>=y.ymax or x.ymax<=y.ymin or x.zmin>=y.zmax or x.zmax<=y.zmin:return 0.
 return intersect(a,b).Volume()
def vol(a):
 g=GProp_GProps();err=BRepGProp.VolumeProperties_s(a.wrapped,g,1e-8,True,False);return (g.Mass(),err)
q=ld(O/'sketch67-final-source-case-tool.step');base=ld(O/'center-battery-front-groove-review.step');stock=ld(P/'seam-proof/center-stock.step');t=intersect(q,stock);assert t.isValid()and len(t.Solids())==1; cq.exporters.export(t,str(O/'sketch67-center-source-tool.step'))
rep={'scope':'separate source native center Sketch67 access step and exterior chamfer; pre-relocated front M4; no original operand','source_full_tool_volume_mm3':q.Volume(),'center_local_tool_volume_mm3':t.Volume(),'guards':{}}
for side in ['left','right']:
 for i,k in enumerate(layout()):rep['guards'][f'{side}-marker-{i+1}']=ov(t,marker(k,side))
for name,p in [('battery-noncompression',R/'center-battery-m4-successor/out-measured-battery/clearance-world.step'),('actual-flipped-pack',O/'flipped-pack-world.step'),('reset-holder',R/'reset-hardware/out/reset-holder-installed.step'),('power-holder',R/'power-holder/out/power-holder-installed.step'),('flush-door',R/'center-door-standard-recess/out/door-standard-world.step'),('plate0',R/'broad-plate-service-v2/out/plate-0-M4-service.step'),('plate1',R/'broad-plate-service-v2/out/plate-1-M4-service.step'),('battery-wire-pair-0',O/'source-lead-v2-guard-0-world.step'),('battery-wire-pair-1',O/'source-lead-v2-guard-1-world.step')]:rep['guards'][name]=ov(t,ld(p))
print('guards',rep['guards'],flush=True);assert max(rep['guards'].values())<1e-5
# Existing source extension guards deliberately occupy source broad cavity; if
# they cross positive tool it is intended vacancy, not component cut.
for name,p in [('front-wire0',O/'front-source-extension-guard-0.step'),('front-wire1',O/'front-source-extension-guard-1.step')]:rep.setdefault('intended_void_intersections',{})[name]=ov(t,ld(p))
b=cut(base,t);rep.update(native_valid=b.isValid(),native_solids=len(b.Solids()),nominal_removed_mm3=base.Volume()-b.Volume());print('actual cut',rep['native_valid'],rep['native_solids'],rep['nominal_removed_mm3'],flush=True);assert b.isValid()and len(b.Solids())==1
s=O/'center-source-front-access-review.step';cq.exporters.export(b,str(s));raw=[]
for tol,ang,relative in [(.025,.1,True),(.025,.1,False),(.03,.12,True),(.015,.08,True)]:
 a=ld(s);f=O/'center-source-front-access-RAW-REVIEW.stl';a.exportStl(str(f),tol,ang,relative=relative);m=mesh_audit(f);m.update(tol=tol,ang=ang,relative=relative);raw.append(m);print('raw',m,flush=True)
 if m['topology_pass']:f.rename(O/'center-source-front-access-RAW-CLEAN-REVIEW.stl');break
rep['raw']=raw;(O/'sketch67-center-integration.json').write_text(json.dumps(rep,indent=2));
assert raw[-1]['topology_pass']
# Native exact common based material accounting (adaptive numerical integration).
new=intersect(base,t);post=intersect(b,t);print('adaptive',flush=True);v0=vol(base);v1=vol(b);v2=vol(new);rep.update(adaptive_before=v0,adaptive_after=v1,adaptive_removed_mm3=v0[0]-v1[0],adaptive_common=v2,material_conservation_mm3=v0[0]-v1[0]-v2[0],post_residual_overlap_mm3=post.Volume());print(rep,flush=True);(O/'sketch67-center-integration.json').write_text(json.dumps(rep,indent=2));assert abs(rep['material_conservation_mm3'])<.001 and rep['post_residual_overlap_mm3']<1e-5
