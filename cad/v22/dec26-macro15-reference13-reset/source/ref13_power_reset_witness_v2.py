"""Reference nice!nano v2 native power+reset wire witness with official
relative 13-position pin names. Absolute board pad datum and actual purchased
switch unknown; verify actual board and polarity before use. No PCB circuit.
"""
from wire_geometry_helper import *
D=D.parent/'reference13-harness-v2';D.mkdir(exist_ok=True);B=D.parent/'reference13';M=Path('narrow-merged');Q=D.parent/'v3';R=Path('..');P=M/'original-plate-recess-successor';C=M/'complete'
pts={
 'battery-positive-feed':[(-10.45,-65.5,1.2),(-10.45,-71.2,1.2),(-7.5,-73.0,.55),(1.5,-73.0,.55),(5.5,-74.9,.55),(23.5,-74.9,.55),(27.5,-75.0,2.35),(28.6,-76.0,4.7),(27.46,-78.2,6),(27.46,-80.0,6)],
 'switch-positive-return':[(-28.38,-87.14,1.9),(-30.7,-83,.55),(-30.7,-76.1,.55),(-14,-76.1,.55),(-10,-74.0,.55),(1.5,-74.0,.55),(5.5,-76.1,.55),(24.5,-76.1,.55),(30.6,-76.8,1.6),(30.6,-77.0,4.6),(30,-78.2,6),(30,-80,6)],
 'battery-negative-direct':[(-11.25,-65.5,1.2),(-11.25,-70.6,1.2),(-16.5,-70.6,.55),(-25,-70.6,.5),(-41.3,-70.6,.5),(-41.3,-83.0,.55),(-43.62,-87.14,1.9)],
 'reset-RST':[(-5,-79.5,4.65),(-5,-79.5,9.4),(-9,-79.5,9.4),(-16,-79.5,3.2),(-18.5,-79.5,.55),(-24,-78.0,.55),(-28.38,-78.0,.55),(-28.38,-79.52,1.9)],
 'reset-GND':[(-5,-81.5,4.65),(-5,-81.5,9.4),(-9,-81.5,9.4),(-16,-81.5,3.2),(-18.5,-81.5,.55),(-24,-83.65,.55),(-28.38,-83.65,.55),(-28.38,-82.06,1.9)]}
rep={'scope':'distinct official-reference 13-position board mechanical power+reset paths, no confirmed user PCB or purchased switch; reset switch wire exits above generic switch body as proxy','wire_OD_mm':.7,'guard_OD_mm':.8,'paths':{}};guards={};joints={}
for n,p in pts.items():
 w,r=native_path(p,3.0);wire=sweep(w,.35);g=sweep(w,.4);guards[n]=g;rep['paths'][n]={'points':p,'length_mm':w.Length(),'min_radius_mm':min(r)};print(n,rep['paths'][n],flush=True)
 for tag,q in [('wire',wire),('guard',g)]:cq.exporters.export(q,str(D/f'{n}-{tag}.step'));q.exportStl(str(D/f'{n}-{tag}.stl'),.025,.1)
# Physical conductor enters plated hole, with nominal cone fillet beneath pad.
# The paired contact intentionally intersects corresponding gold annulus only.
for n,x,y in [('B+',-28.38,-87.14),('B-',-43.62,-87.14),('RST',-28.38,-79.52),('GND',-28.38,-82.06)]:
 q=cq.Solid.makeCone(.35,.70 if n=='GND' else .75,.66,V(x,y,1.9));c=cq.Solid.makeCylinder(.2,1.54,V(x,y,2.56));joints[n]=valid(q.fuse(c).clean(),'nominal through-hole solder envelope');cq.exporters.export(joints[n],str(D/f'{n}-solder-proxy.step'))
for n in ['feed-switch','return-switch']:joints[n]=ld(Q/f'{n}-solder-guard.step')
rep['wire_guard_pair_overlap']={a+' / '+b:overlap(v,guards[b])for i,(a,v)in enumerate(guards.items())for b in list(guards)[i+1:]};print('wire mutually',rep['wire_guard_pair_overlap'],flush=True);(D/'reference13-power-reset.json').write_text(json.dumps(rep,indent=2))
parts={'cover':ld(P/'bottom-cover.step'),'door':ld(P/'battery-door.step'),'M4':ld(P/'all-five-common-SHCS.step'),'pack':ld(C/'measured-pack-REVIEW.step'),'nrf-holder':ld(D.parent/'macro-nrf-holder.step'),'reset-holder':ld(C/'reset_holder-positive-REVIEW.step'),'reset-button':ld(C/'reset_body_placeholder-positive-REVIEW.step'),'power-holder':ld(C/'power_holder-positive-REVIEW.step')}
for k in ['pcb','gold','metal','chip','cream']:parts['nrf-'+k]=ld(B/f'ref13-macro-{k}.step')
for k in ['body-envelope','pin-envelope-1','pin-envelope-2','pin-envelope-3','stem-envelope']:parts['switch-'+k]=ld(R/'power-holder/out'/f'power-switch-{k}.step').translate((30,-43,0))
rep['positive_guard_overlaps']={}
for n,g in {**guards,**joints}.items():
 rep['positive_guard_overlaps'][n]={k:overlap(g,p)for k,p in parts.items()};print('actual positive guard',n,rep['positive_guard_overlaps'][n],flush=True)
(D/'reference13-power-reset.json').write_text(json.dumps(rep,indent=2));
crop=ld(D.parent/'reference13-harness/actual-final-power-body-crop.step');cq.exporters.export(crop,str(D/'actual-final-power-body-crop.step'));print('actual crop',crop.isValid(),len(crop.Solids()),flush=True)
rep['actual_body_overlap']={}
for n,g in {**guards,**joints}.items():
 a=intersect(g,crop);rep['actual_body_overlap'][n]=a.Volume();print('actual body',n,a.Volume(),[(s.Volume(),bbox(s))for s in a.Solids()if s.Volume()>1e-7],flush=True)
(D/'reference13-power-reset.json').write_text(json.dumps(rep,indent=2))
