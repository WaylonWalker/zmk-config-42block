"""Replay the exact source-native compact lower/cover/hatch, then actual motion.
Upper intentionally excluded, no source markers altered or re-certified."""
from compact_front_recovered import *
from door_m4 import Battery, Hardware, screw
from pilot_roof_native import roof_tip_tool
from plate_m4_recess import PlateRecess,plate_m4_recess
from measured_eemb import build as pack_build
from dataclasses import replace
from pathlib import Path

def rounded(w,d,r,z,h,x=0,y=0):return rr(w,d,r,z,h).translate((x,y,0))
def center(q,x,y,z):
 b=q.BoundingBox();return q.translate((x-(b.xmin+b.xmax)/2,y-(b.ymin+b.ymax)/2,z-b.zmin))
def hatch(z,h,a=0):
 return valid(rounded(36+2*a,50+2*a,3+a,z,h,9,0).fuse(rounded(16.5+2*a,19+2*a,2+a,z,h,9,29.6),rounded(16.5+2*a,17+2*a,2+a,z,h,9,-29)).clean(),'hatch')
def check(q,n):return valid(q,n)
def main():
 O=Path('out');O.mkdir(exist_ok=True)
 print('start',flush=True);p=Battery();h=Hardware();P=pack_build();pack=center(P['pack'],9,0,.4);guard=center(P['clearance'],9,0,.4);terminal=P['terminal_guard'].translate(pack.Center()-P['pack'].Center())
 barrier=box(-8.8,26.8,-24.8,24.8,9.6,10.6)
 base=check(rr(92,84,5,0,11).cut(box(-8,26,-24,24,-.1,11.1),box(-9,27,-25,25,9.5,11.1),box(-44,-22,-42,-3,-.1,14)),'native base')
 print('base generated',flush=True);joins=[];ss=[];joinxy=[(-38,34),(38,34),(-10,-35),(38,-34)]
 for xy in joinxy:
  x,y=xy;t=plate_m4_recess(PlateRecess(plate_bottom=0,seat_z=7,boss_top=11),xy)
  base=check(base.cut(t),'join');joins.append(screw(p,replace(h,seat_z=7)).translate((x,y-p.screw_y,0)))
 print('four joins complete',flush=True);cover=check(rr(92,84,5,-2,2).cut(hatch(-2.1,2.2,.2)),'cover');door=hatch(-2,2)
 for role,xy in [('door',(9,-31.5)),('door',(9,33.5)),('cover',(-34,14)),('cover',(40,-10)),('cover',(40,10))]:
  x,y=xy;t=roof_tip_tool(p,h).translate((x,y-p.screw_y,0));base=check(base.cut(t),'service pilot')
  q=door if role=='door' else cover;q=check(q.fuse(cq.Solid.makeCylinder(h.boss_radius,h.boss_top,V(x,y,0))).clean(),'boss');q=check(q.cut(plate_m4_recess(PlateRecess(h.cover_bottom,h.seat_z,h.boss_top),xy)),'recess')
  if role=='door':door=q
  else:cover=q
  ss.append(screw(p,h).translate((x,y-p.screw_y,0)))
 print('five service stations complete',flush=True)
 # Exact lower portion of recovered closure/capture; no upper or source cutter imported.
 c0=rr(92,84,5,0,11).intersect(box(-45,-21,-42.1,-40.3,0,11));c0=check(c0.cut(poly(USB,-43,-40.20)),'front opening')
 base=check(base.fuse(c0).clean(),'front closure')
 rails=[poly(LOW,-39.95,-4.65),poly(mir(LOW),-39.95,-4.65)]
 stops=[poly(REAR,-4.65,-2.95),poly(mir(REAR),-4.65,-2.95)]
 base=check(base.fuse(*rails,*stops).clean(),'captured rails and stops')
 t,_=power(rounds=False);t=t.translate((22,-42,5.8));base=check(base.cut(t).clean(),'real power opening')
 print('capture and power cut complete',flush=True);H=power_pose(holder());G=power_pose(grip_in_holder(grip(grooved=True)))
 print('switch modeled',flush=True);board,groups,headers,core,keeper,detail,raw=hardware();print('hardware modeled',flush=True)
 report={'scope':'exact lower native replay; upper and V9a marker geometry unchanged, not re-certified; nominal electrical/component fit only','dimensions_mm':[92,84,11],'raw':{},'static':{},'withdrawal':[],'frame_insertion':[],'hatch_removal':[],'pack_removal':[]}
 fixtures={'cover':cover,'door':door,'pack_clearance':guard,'terminal_guard':terminal,'barrier':barrier,'hidden_M4':comp(joins),'service_M4':comp(ss)}
 for name,q in [('lower-capture',base),('bottom-cover',cover),('battery-door',door)]:
  report['raw'][name]=emit(q,O/name,True,True); print(name,report['raw'][name],flush=True)
  assert report['raw'][name]['topology_pass']
 for k,v in fixtures.items():report['static']['lower/'+k]=ov(base,v)
 for name,q in {'board':board,**headers,'core':core,'keeper':keeper,'power_holder':H,'power_grip':G}.items():
  report['static'][name]={k:ov(q,v)for k,v in {'lower':base,**fixtures}.items()};print(name,report['static'][name],flush=True)
 moving=comp([board,headers['male-housing'],headers['male-metal']]);frame=comp([core,keeper])
 # Female socket engagement is intended, not included in a collision guard;
 # frame, actual case, hidden join, pack and power components are stationary.
 withdrawal={'base':base,'fixed_sled_frame':frame,'pack_clearance':guard,'terminal_guard':terminal,'hidden_join':comp(joins),'power_holder':H,'power_grip':G}
 for z in [0]+[-i*.25 for i in range(1,49)]:
  q=moving.translate((0,0,z));r={'dz':z,**{k:ov(q,v)for k,v in withdrawal.items()}};report['withdrawal'].append(r)
  if any(v>1e-6 for k,v in r.items() if k!='dz'):print('withdrawal collision',r,flush=True)
 fixed=comp([core,keeper,headers['female-housing'],headers['female-metal']])
 for z in [0,.25,.5,1,2,4,6,10,18]:
  report['frame_insertion'].append({'dz':z,'lower':ov(fixed.translate((0,0,z)),base)})
 for z in [0,-.25,-.5,-1,-2,-4,-8,-15]:
  q=door.translate((0,0,z));report['hatch_removal'].append({'dz':z,'base':ov(q,base),'cover':ov(q,cover),'pack':ov(q,guard),'hidden_join':ov(q,comp(joins))})
 # Pouch/terminal envelope separately, after hatch and its two screws removed.
 remain=comp(ss[2:]);stationary={'base':base,'cover':cover,'hidden_join':comp(joins),'remaining_cover_screws':remain}
 for z in [0,-.25,-.5,-1,-2,-4,-6,-8,-10,-15]:
  q=comp([guard,terminal]).translate((0,0,z));report['pack_removal'].append({'dz':z,**{k:ov(q,v)for k,v in stationary.items()}})
 port=box(-39.6,-26.4,-59.7,-39.71,.2,6.6);report['nominal_USB_guard']={'base':ov(port,base),'cover':ov(port,cover)}
 report['limits']=['sampled poses not continuous sweep','upper not rebuilt','no wires/physical board/header/pouch/print fit or power qualification','actual header metal insertion intended contact','no full-case release']
 (O/'lower-service-audit.json').write_text(json.dumps(report,indent=2))
 print('withdrawal max',max(v for a in report['withdrawal']for k,v in a.items()if k!='dz'),'frame entry max',max(a['lower']for a in report['frame_insertion']),'hatch max',max(v for a in report['hatch_removal']for k,v in a.items()if k!='dz'),'pack max',max(v for a in report['pack_removal']for k,v in a.items()if k!='dz'),flush=True)
 for name,q in [('measured-pack',pack),('pack-clearance',guard),('terminal-guard',terminal),('reference-board-moving',moving),('reference-sled-frame',frame),('power-holder',H),('power-grip',G)]:emit(q,O/name)
if __name__=='__main__':main()
