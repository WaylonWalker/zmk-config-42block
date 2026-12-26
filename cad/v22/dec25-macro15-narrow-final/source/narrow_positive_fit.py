"""Actual final native case and positive source-generated hardware envelope fit.
Source compatible purchased hardware remains unmeasured. No original imports."""
from narrow_merged import *
from door_m4 import screw
D=Path('narrow-merged/complete');p=Narrow();L=Layout(width=p.stock_width,back=p.back_y);S=Slack();bp=Battery();h=Hardware()
body=valid(cq.importers.importStep(str(D/'case.step')).val(),'final native body')
cover_path=D/'bottom-cover.step'
def ld(path):return valid(cq.importers.importStep(str(path)).val(),str(path))
# Actual power positive native holder/grip already in original local installed
# datum of our source-generated checkpoint; shift rigidly to new CAD placement.
pp=Path('../power-holder/out')
power={k:ld(pp/f'power-{k}-installed.step').translate((30,-43,0)) for k in ('holder','grip')}
# Actual reset positive source generated installed datum; positive local ear
# y-7.5 rotates 180 into old negative aux+Y, then +90 to macro negative yaw.
rp=Path('../reset-hardware/out')
ry=L.reset_y+S.reset_shift_y
reset={'holder':place(ld(rp/'reset-holder-local.step'),L.reset_x,ry,270,0)}
for k in ('body','stem'):
 q=ld(rp/f'reset-button-{k}-envelope.step').translate((0,24,0))
 reset[k+'_placeholder']=place(q,L.reset_x,ry,90,0)
parts={**{'power_'+k:v for k,v in power.items()},**{'reset_'+k:v for k,v in reset.items()}}
r={'status':'actual final native CAD positive-assembly envelope static fit; purchase tolerances and switch products unmeasured','case_interference_mm3':{k:overlap(body,v) for k,v in parts.items()},'fit_scope':'native positive power holder/grip and reset holder; button envelopes placeholders; not physical actuator or voltage testing','M4_screw_case_overlap_mm3':[]}
for x,y in mounts(p):
 q=screw(bp,h).translate((x,y-bp.screw_y,0));r['M4_screw_case_overlap_mm3'].append(overlap(body,q))
if cover_path.exists():
 cover=ld(cover_path);r['cover_interference_mm3']={k:overlap(cover,v) for k,v in parts.items()};r['M4_screw_cover_overlap_mm3']=[overlap(cover,screw(bp,h).translate((x,y-bp.screw_y,0))) for x,y in mounts(p)]
print(json.dumps(r,indent=2),flush=True);(D/'positive-hardware-fit.json').write_text(json.dumps(r,indent=2))
for n,v in parts.items():cq.exporters.export(v,str(D/(n+'-positive-REVIEW.step')))
