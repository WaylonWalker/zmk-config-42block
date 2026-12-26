"""Read-only isolated V3 angled coupon optional wrong-length capacity study.
Original geometry and 3-2-1 datums unchanged; no torque rating."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'dec26-determinate-alignment-coupon'))
from determinate import *
from datum_audit import audit
def vol(q):return q.Volume() if q.Solids() else 0.
def g(p):
 end=p.s+p.n*(p.grip+p.insert_len+p.tip_extra)
 # Conservatively widen all straight circles by .8, and expand apex in
 # print Z by .8. This is a sampled native shell guard, not FEA.
 a=cyl(p,p.grip+p.insert_len,p.grip+p.insert_len+p.tip_extra,p.pilot_r+.8)
 b=cq.Solid.makeLoft([cq.Wire.makeCircle(p.pilot_r+.8,end,p.n),cq.Wire.makeCircle(.85,end+V(0,0,5.15),V(0,0,1))],ruled=True)
 return a.fuse(b).clean()
def scr(p,L):return cyl(p,-p.head_h,0,p.head_r).fuse(cyl(p,0,L,2)).clean()
def main():
 p0=P();a0,b0=parts(p0);h,sh,oldpi,ins,bg,s,drv,heat=hardware(p0)
 a=a0.cut(h,sh).clean();b_old=b0.cut(oldpi).clean()
 rows=[]
 for j in range(79,78,-1):
  p=replace(p0,tip_extra=j/10)
  _,_,pi,_,_,_,_,_=hardware(p)
  d=pi.cut(oldpi).clean();outside=vol(d.cut(b0))
  b=b0.cut(pi).clean()
  if not b.isValid()or len(b.Solids())!=1:continue
  gs=g(p).cut(pi).clean();missing=vol(gs.cut(b))
  r=dict(extra=p.tip_extra,added_cut_outside_original_side_mm3=outside,expanded_0p8_roof_shell_missing_mm3=missing,overlap_center_side=ov(a,b))
  if j in (70,60,50,40,30,20,14):print('screen',r,flush=True)
  rows.append(r)
  if max(outside,missing,r['overlap_center_side'])>1e-6:continue
  datum=audit(p,a,b,(0,0,0))
  if datum['counts']!={'X':2,'Y':1,'Z':3} or not datum['all_compressive']:continue
  r['datum']=datum;r['length_envelopes']=[dict(length=L,extra_straight=p.tip_extra+8-L,side_overlap=ov(scr(p,L),b),center_overlap=ov(scr(p,L),a))for L in (8,10,12)]
  r['insert_original_guard_missing']=vol(ins.cut(b0));r['driver_overlap']=ov(drv,a);r['heater_overlap']=ov(heat,b)
  # Test angular and lateral insert placement offsets along straight overrun.
  r['transverse_offset_guard']=[]
  for u,v in ((-.35,-.35),(-.35,.35),(.35,-.35),(.35,.35),(0,0)):
   off=p.u*u+p.v*v
   for L in (8,10,12):
    e=cyl(p,-p.head_h,0,p.head_r,off).fuse(cyl(p,0,L,2,off)).clean()
    r['transverse_offset_guard'].append(dict(u=u,v=v,length=L,case_overlap=ov(e,b),center_overlap=ov(e,a)))
  out=Path('angled79');out.mkdir(exist_ok=True);(out/'report.json').write_text(json.dumps(dict(scope='unmarked native V3 geometry isolated tip-clearance successor; no physical print/torque rating',screen=rows,selected=r),indent=2))
  cq.exporters.export(b,str(out/'side-optional-relief.step'));cq.exporters.export(a,str(out/'center-unmodified-native.step'));b.exportStl(str(out/'side-optional-relief.stl'),.015,.08,relative=False)
  print('SELECTED',r,flush=True);break
 else:
  out=Path('angled79');out.mkdir(exist_ok=True);(out/'report.json').write_text(json.dumps(dict(screen=rows,selected=None),indent=2));print('No full shell guard passing solution; retain V3',flush=True)
if __name__=='__main__':main()
