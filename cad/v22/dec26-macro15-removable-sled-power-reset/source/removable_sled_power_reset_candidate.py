"""New separate mechanical candidate; actual previous power/reset native
routes preserved. Same logical endpoints but insulated wires climb outside
new machine-pin rails and approach permanent sled-side solder tails above
frame. Purchased hardware/current/electrical mapping unverified."""
from wire_geometry_helper import *
from narrow_merged import cut
D=D.parent/'removable-sled-harness';D.mkdir(exist_ok=True);B=D.parent/'reference13';M=Path('narrow-merged');P=M/'original-plate-recess-successor';C=M/'complete';N=Path('../nrf-socket-sled/out-capture-gap-v2');X=D.parent/'reference13-harness-v2'
old=json.loads((X/'reference13-power-reset.json').read_text());oldpts={k:v['points']for k,v in old['paths'].items()};pts={}
pts['battery-positive-feed']=oldpts['battery-positive-feed']
pts['switch-positive-return']=[(-27.58,-87.14,12),(-25.1,-87.14,12),(-25.1,-87.14,.55),(-30.7,-83,.55)]+oldpts['switch-positive-return'][2:]
pts['battery-negative-direct']=oldpts['battery-negative-direct'][:-1]+[(-46.8,-87.14,.55),(-46.8,-87.14,12),(-44.42,-87.14,12)]
pts['reset-RST']=oldpts['reset-RST'][:-2]+[(-25.1,-79.52,.55),(-25.1,-79.52,12),(-27.58,-79.52,12)]
pts['reset-GND']=oldpts['reset-GND'][:-2]+[(-25.1,-82.06,.55),(-25.1,-82.06,12),(-27.58,-82.06,12)]
parts={k:ld(N/f'{k}.step')for k in ['male-housing','male-metal','female-housing','female-metal','sled-main-native','sled-keeper-native']}
parts.update({f'reference13-{k}':ld(B/f'ref13-macro-{k}.step')for k in ['pcb','gold','metal','chip','cream']})
parts.update({'cover':ld(P/'bottom-cover.step'),'door':ld(P/'battery-door.step'),'M4':ld(P/'all-five-common-SHCS.step'),'pack':ld(C/'measured-pack-REVIEW.step'),'pack-guard':ld(C/'measured-clearance-REVIEW.step'),'reset-holder':ld(C/'reset_holder-positive-REVIEW.step'),'power-holder':ld(C/'power_holder-positive-REVIEW.step')})
# Exact source native previous body crop minus already verified local reset
# relief, not original input; full same material cut already proved separately.
body=valid(cut(ld(X/'actual-final-power-body-crop.step'),ld(X/'reset-wire-source-tool.step')),'actual latest source native local body')
print('parts loaded, actual native case crop',bbox(body),flush=True)
report={'scope':'new detachable solder-tail geometry candidate, no physical solder or purchased electrical certification','paths':{},'pair_guard_overlap':{},'bare_contact':{},'same_owner_wire_material':'30AWG silicone flexible; assumed .7 insulated OD and .8 guard; measured nominal core .255'}
guards={};joints={}
for k,p in pts.items():
 w,rs=native_path(p,2.0);wire=sweep(w,.35);g=sweep(w,.4);guards[k]=g
 report['paths'][k]={'points':p,'native_length_mm':w.Length(),'min_radius_mm':min(rs),'guard_body_overlap':overlap(g,body),'guard_positive_overlap':{n:overlap(g,v)for n,v in parts.items()}}
 print(k,report['paths'][k],flush=True)
 for tag,q in [('wire',wire),('guard',g)]:cq.exporters.export(q,str(D/f'{k}-{tag}.step'));q.exportStl(str(D/f'{k}-{tag}.stl'),.025,.1)
for n,q in [('B+',(-28.38,-87.14,12)),('B-',(-43.62,-87.14,12)),('RST',(-28.38,-79.52,12)),('GND',(-28.38,-82.06,12))]:
 x,y,z=q;side=1 if x>-36 else -1;start=(x+.8*side,y,z);j=piece(start,q,.1275);joints[n]=j;reg=cq.Solid.makeCylinder(.625,1.3,V(x,y,z-.65))
 report['bare_contact'][n]={'native_contact_proxy_center':q,'joint_overlap_actual_body':overlap(j,body),'joint_overlaps':{k:overlap(j,v)for k,v in parts.items()},'joint_proxy_outside_intended_solder_region_mm3':cut(j,reg).Volume()};cq.exporters.export(j,str(D/f'{n}-bare-contact.step'));print('nominal contact',n,report['bare_contact'][n],flush=True)
for i,(k,g) in enumerate(guards.items()):
 for n,h in list(guards.items())[:i]:report['pair_guard_overlap'][k+' / '+n]=overlap(g,h)
(D/'mechanical-removable-sled-power-reset-candidate.json').write_text(json.dumps(report,indent=2));print('pair guards',report['pair_guard_overlap'],flush=True)
