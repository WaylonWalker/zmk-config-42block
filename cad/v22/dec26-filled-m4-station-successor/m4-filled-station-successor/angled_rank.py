"""Wall-rank proof for same V3 angled native capsule, unchanged datum topologies."""
from angled_relief import *
def larger_shell(p,w):
 end=p.s+p.n*(p.grip+p.insert_len+p.tip_extra)
 a=cyl(p,p.grip+p.insert_len,p.grip+p.insert_len+p.tip_extra,p.pilot_r+w)
 b=cq.Solid.makeLoft([cq.Wire.makeCircle(p.pilot_r+w,end,p.n),cq.Wire.makeCircle(.05+w,end+V(0,0,4.35+w),V(0,0,1))],ruled=True)
 return a.fuse(b).clean()
p0=P();a0,b0=parts(p0);h,sh,pi0,*_=hardware(p0);a=a0.cut(h,sh).clean()
rows=[]
for w in (1.6,1.2,.8):
 for j in range(85,13,-1):
  p=replace(p0,tip_extra=j/10);_,_,pi,*_=hardware(p)
  d=pi.cut(pi0).clean();o=vol(d.cut(b0))
  if o>1e-6:continue
  b=b0.cut(pi).clean()
  if not b.isValid()or len(b.Solids())!=1:continue
  s=larger_shell(p,w).cut(pi).clean();miss=vol(s.cut(b))
  if miss>1e-6:continue
  dat=audit(p,a,b,(0,0,0));assert dat['counts']=={'X':2,'Y':1,'Z':3} and dat['all_compressive']
  r=dict(wall_guard_mm=w,tip_extra_mm=p.tip_extra,roof_peak_z=(p.s+p.n*(p.grip+p.insert_len+p.tip_extra)).z+4.35,expanded_shell_missing=miss,delta_outside=o,datum=dat,wrong_lengths=[dict(length=L,margin=p.tip_extra+8-L,side_overlap=ov(scr(p,L),b),center_overlap=ov(scr(p,L),a))for L in (8,10,12)])
  print('RANK',w,j,r['wrong_lengths'],flush=True);rows.append(r);break
 else:rows.append(dict(wall_guard_mm=w,unavailable=True))
 (Path('angled')/'rank.json').write_text(json.dumps(rows,indent=2))
