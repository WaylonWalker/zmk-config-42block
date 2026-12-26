from round_header_native_v2 import *
from pathlib import Path
import json,sys
R=Path(__file__).resolve().parent;S=R.parent;D=R/'out-capture-gap-v2';D.mkdir(exist_ok=True)
sys.path.insert(0,str(S/'macro15'));from raw_mesh_audit_vector import audit
def v(q):return sum(s.Volume()for s in q.Solids())
def co(a,b):return v(a.intersect(b))
def comp(a):return cq.Compound.makeCompound(a)
p=Header(mating_face_gap=.75);a=build(p)
r={'scope':'native round machine pin housing and metal representation, uncertain photo dimensions; no physical contact/solder/purchased stack guarantee','params':asdict(p),'stack_mm':{'pcb_top':p.board_top,'male_face':p.male_face,'female_base':p.female_base,'female_top':p.female_top,'tail_tip':p.tail_tip,'nominal_mating_engagement':p.male_mating-p.mating_face_gap},'groups':{}}
for k,parts in a.items():
 q=comp(parts);cq.exporters.export(q,str(D/(k+'.step')));f=D/(k+'.stl');q.exportStl(str(f),.015,.1,relative=False);au=audit(f);assert au['connected_components']==len(parts) and not any(au[n]for n in ['degenerate','boundary_edges','nonmanifold_edges','winding_conflict_edges']);r['groups'][k]={'native_solids':len(parts),'raw':au}
r['male_metal_housing_overlap']=co(comp(a['male-metal']),comp(a['male-housing']));r['female_metal_housing_overlap']=co(comp(a['female-metal']),comp(a['female-housing']));r['mated_male_female_metal_overlap']=co(comp(a['male-metal']),comp(a['female-metal']));r['mated_plastics_overlap']=co(comp(a['male-housing']),comp(a['female-housing']));r['male_pin_female_housing_overlap']=co(comp(a['male-metal']),comp(a['female-housing']))
print(json.dumps(r,indent=2),flush=True)
(D/'native-headers-audit.json').write_text(json.dumps(r,indent=2));(D/'mechanical-tail-map.json').write_text(json.dumps({'scope':'13 reference board row positions only, actual purchased count/pin mapping pending; no electric assignment','tail_axes':[dict(row=i,index=j,x=x,y=y,tail_base_z=p.female_top,tail_tip_z=p.tail_tip,nominal_guard_d=1.25,nominal_solder_center_z=11.98)for i,x in enumerate(p.xs)for j,y in enumerate(p.ys)]},indent=2))
