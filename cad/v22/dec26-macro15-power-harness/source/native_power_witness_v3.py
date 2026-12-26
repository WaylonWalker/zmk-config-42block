"""Independent native power harness paths and guard envelopes (not electrical netlist).
Actual case+assembled native positives used only for read-only clearance. Board
pads and switch pins representative; verify actual device and polarity before wiring.
"""
from pathlib import Path
import sys,math,json,numpy as np,cadquery as cq
sys.path[:0]=['.'];from narrow_merged import overlap,valid,bbox,intersect
V=cq.Vector;D=Path('power-harness/v3');D.mkdir(exist_ok=True);M=Path('narrow-merged');C=M/'complete';P=M/'original-plate-recess-successor';R=Path('..')
def ld(p):return cq.importers.importStep(str(p)).val()
def vv(p):return V(*map(float,p))
def native_path(pts,desired=3.0):
 a=np.array(pts,float);n=len(a);ts=np.zeros(n);rs=np.zeros(n);theta=np.zeros(n);lengths=np.linalg.norm(np.diff(a,axis=0),axis=1)
 for i in range(1,n-1):
  u=(a[i]-a[i-1])/lengths[i-1];w=(a[i+1]-a[i])/lengths[i];theta[i]=math.acos(float(np.clip(u@w,-1,1)));t=math.tan(theta[i]/2)
  if t>1e-8:ts[i]=min(desired*t,.45*lengths[i-1],.45*lengths[i]);rs[i]=ts[i]/t
 es=[];start=a[0]
 for i in range(1,n-1):
  if ts[i]<1e-8:continue
  u=(a[i]-a[i-1])/lengths[i-1];w=(a[i+1]-a[i])/lengths[i];x=a[i]-u*ts[i];y=a[i]+w*ts[i];c=x+rs[i]*(w-u*(u@w))/np.linalg.norm(w-u*(u@w));mid=c+rs[i]*(x+y-2*c)/np.linalg.norm(x+y-2*c)
  if np.linalg.norm(x-start)>1e-8:es.append(cq.Edge.makeLine(vv(start),vv(x)))
  es.append(cq.Edge.makeThreePointArc(vv(x),vv(mid),vv(y)));start=y
 if np.linalg.norm(a[-1]-start)>1e-8:es.append(cq.Edge.makeLine(vv(start),vv(a[-1])))
 w=cq.Wire.assembleEdges(es);assert w.isValid();return w,[float(r)for r in rs if r>1e-8]
def sweep(w,r):
 e=w.Edges()[0];p=e.startPoint();v=e.tangentAt(0);return valid(cq.Solid.sweep(cq.Wire.makeCircle(r,p,v),[],w,makeSolid=True,isFrenet=False),'native insulated witness')
def piece(a,b,r):a=vv(a);b=vv(b);v=b-a;return valid(cq.Solid.makeCylinder(r,v.Length,a,v.normalized()),'native solder clearance envelope')
pts={
 'battery-positive-feed':[(-10.45,-65.5,1.2),(-10.45,-71.2,1.2),(-7.5,-73.0,.55),(1.5,-73.0,.55),(5.5,-74.9,.55),(23.5,-74.9,.55),(27.5,-75.0,2.35),(28.6,-76.0,4.7),(27.46,-78.2,6),(27.46,-80.0,6)],
 'switch-positive-return':[(-30.7,-86.15,1.9),(-30.7,-82,.55),(-30.7,-76.1,.55),(-14,-76.1,.55),(-10,-74.0,.55),(1.5,-74.0,.55),(5.5,-76.1,.55),(24.5,-76.1,.55),(30.6,-76.8,1.6),(30.6,-77.0,4.6),(30,-78.2,6),(30,-80,6)],
 'battery-negative-direct':[(-11.25,-65.5,1.2),(-11.25,-70.6,1.2),(-16.5,-70.6,.55),(-25,-70.6,.5),(-41.3,-70.6,.5),(-41.3,-83.0,.55),(-41.3,-86.15,1.9)]}
# Solder at representative pins near y=-80.4 (actual physical pin common/out unknown),
# representative nice!nano positive board pads adjacent USB x=-41.3/-30.7,y=-86.95,z2.57.
joints={'feed-switch':((27.46,-80.0,6),(27.46,-80.55,6)), 'return-switch':((30,-80.,6),(30,-80.55,6)), 'return-board':((-30.7,-86.15,1.9),(-30.7,-86.15,2.56)), 'negative-board':((-41.3,-86.15,1.9),(-41.3,-86.15,2.56))}
rep={'scope':'actual native mechanical 3-conductor routing witness; no electrical mapping or physical connector claimed','wire_od_mm':.7,'guard_od_mm':.8,'switch_joints_guard_od_mm':1.25,'representative_board_nominal_solder_proxy_OD_mm':.4,'board_solder_caution':'actual source board photo-informed approximation; conservative .9 mm solder guard intersects representative nearby metal, not electrically certified; .4 proxy bare-wire joint only','paths':{}};wires={};guards={};js={}
for n,p in pts.items():
 w,r=native_path(p,3.0);q=sweep(w,.35);g=sweep(w,.4);wires[n]=q;guards[n]=g;rep['paths'][n]={'control_points':p,'length_mm':w.Length(),'actual_arc_radii_mm':r,'minimum_arc_radius_mm':min(r)};print(n,rep['paths'][n],flush=True)
 for name,s in [('wire',q),('guard',g)]:cq.exporters.export(s,str(D/f'{n}-{name}.step'));s.exportStl(str(D/f'{n}-{name}.stl'),.025,.1)
for n,(a,b) in joints.items():
 q=piece(a,b,.20 if n.endswith('board')else .625);js[n]=q;cq.exporters.export(q,str(D/f'{n}-solder-guard.step'))
rep['wire_guard_mutual']={a+' / '+b:overlap(v,guards[b])for i,(a,v)in enumerate(guards.items())for b in list(guards)[i+1:]};print('wire mutual',rep['wire_guard_mutual'],flush=True)
(D/'native-power-wire-witness.json').write_text(json.dumps(rep,indent=2));
# Actual assembled positive parts plus body crop (only read-only local intersection).
def pose(q):return q.translate((-180,60,0)).rotate((0,0,0),(0,0,1),-90).translate((-36,-91,0))
parts={'cover':ld(P/'bottom-cover.step'),'door':ld(P/'battery-door.step'),'M4':ld(P/'all-five-common-SHCS.step'),'pack':ld(C/'measured-pack-REVIEW.step'),'nrf-holder':ld(D.parent/'macro-nrf-holder.step'),'nrf-PCB':ld(D.parent/'macro-nrf-representative-pcb.step'),'reset-holder':ld(C/'reset_holder-positive-REVIEW.step'),'power-holder':ld(C/'power_holder-positive-REVIEW.step')}
for k in ['body-envelope','pin-envelope-1','pin-envelope-2','pin-envelope-3','stem-envelope']:parts['switch-'+k]=ld(R/'power-holder/out'/f'power-switch-{k}.step').translate((30,-43,0))
for k in ['gold','metal','chip','cream']:parts['nrf-'+k]=pose(ld(R/'recovered-positive-hardware/out/nrf-v2-refined'/f'nrf-v2-installed-{k}.step'))
rep['positive_guard_overlaps']={}
for n,g in {**guards,**js}.items():
 rep['positive_guard_overlaps'][n]={k:overlap(g,p)for k,p in parts.items()};print('actual positive guard',n,rep['positive_guard_overlaps'][n],flush=True)
(D/'native-power-wire-witness.json').write_text(json.dumps(rep,indent=2));
crop=ld(D.parent/'v2/native-body-front-crop.step');print('native actual body crop valid',crop.isValid(),len(crop.Solids()),flush=True);cq.exporters.export(crop,str(D/'native-body-front-crop.step'))
rep['actual_body_case_overlap']={}
for n,g in {**guards,**js}.items():
 v=overlap(g,crop);rep['actual_body_case_overlap'][n]=v;print('actual body overlap',n,v,flush=True)
(D/'native-power-wire-witness.json').write_text(json.dumps(rep,indent=2))
