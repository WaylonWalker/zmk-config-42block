"""Actual generated 295mm native stock coverage and front USB pocket fit."""
from compact_screen import *
from pathlib import Path
base,hw,pos=hardware();root=Path('proof-16.5/narrow36');center=load(str(Path('joined-compact36')/root/'center-stock.step'));right=load(str(Path('joined-compact36')/root/'right-stock.step'));stock=load(str(Path('joined-compact36')/root/'stock.step'));f=candidate(16.5);o=stock_parameters(f);keys=build_layout(f)
rows=[]
for n,s,q in hw:
 full=q.Volume();r={'component':n,'center_missing_mm3':max(0.,full-overlap(q,center)),'lateral_guard_1mm_missing_mm3':max(0.,*(full-overlap(q.translate((d,0,0)),center) for d in [-1,1]))};rows.append(r);print(r,flush=True)
nrf=load('right-controller/holder-v3-True.step');pocket=nrf.rotate((0,0,0),(0,0,1),-90).translate((o.wrist_center_x,o.front_y-o.wrist_depth,0));print('front source pocket actual native stock',bounds(pocket),flush=True);whole=overlap(pocket,stock);onright=overlap(pocket,right)
# Native full lower bbox safe screen, actual switches can be screened only if bounds meet.
T=load('porta-geometry/lower-v9a/generated-native-negative.step');conf=[]
for i,k in enumerate(keys):
 t=placed(T,k,'right');v=overlap(pocket,t)
 if v>1e-6:conf.append(dict(key=i+1,overlap_mm3=v))
r={'candidate_d_mm':16.5,'width_mm':2*o.half_width,'center_hardware':rows,'nrf_front_pocket_whole_stock_mm3':whole,'nrf_front_pocket_in_right_mm3':onright,'front_pocket_center_hardware_overlap_mm3':sum(overlap(pocket,s) for _,s,_ in hw),'front_pocket_full_switch_overlap':conf};print(r,flush=True);Path('candidate-16.5-hardware.json').write_text(json.dumps(r,indent=2))
