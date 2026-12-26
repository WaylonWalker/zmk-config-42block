from center_propagation import *
new=load(O/'after-42-valid.step');rows=[]
for side in ['right','left']:
 t=cq.importers.importStep(str(R/'wiring-native/out'/f'{side}-column-rail-guards.step')).val()
 for i,q in enumerate(t.Solids(),1):
  v=common(new,q);row=dict(side=side,column=i,actual_center_material_intrusion_mm3=v);rows.append(row);print(row,flush=True)
(O/'lower-rail-gates.json').write_text(json.dumps(dict(status='actual lower center only; upper cuts z>=10.1 cannot change rail center z4',rows=rows),indent=2))
