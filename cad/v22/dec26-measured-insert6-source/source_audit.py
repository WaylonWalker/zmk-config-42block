"""Prepared native local guard audit. Not executed until cloud stable and
owner/root approves bounded CAD. No current printed coupon/full case edits."""
import argparse,sys,json,importlib.util
from pathlib import Path
import cadquery as cq
from dataclasses import replace
from measured_insert import *
V=cq.Vector
def vol(q):return sum(x.Volume(1e-8)for x in q.Solids())
def ov(a,b):return vol(a.intersect(b))
def valid(q):assert q.isValid() and len(q.Solids())==1;return q
def module(name,path):
 spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m);return m
def main():
 a=argparse.ArgumentParser();a.add_argument('--repo',type=Path,required=True);a.add_argument('--out',type=Path,required=True);a.add_argument('--family',choices=('V2','V3'),required=True);u=a.parse_args()
 root=u.repo.resolve()/'cad/v22';d=u.out;d.mkdir(exist_ok=True,parents=True)
 v2=module('v2_source',root/'dec26-draw-in-coupon/drawin.py');v2d=module('v2_deep_source',root/'dec26-draw-in-deep-relief/drawin_deep.py');v3=module('v3_source',root/'dec26-determinate-alignment-coupon/determinate.py')
 pM=MeasuredInsert();rows=[]
 existing=[('V2 baseline',v2,v2.P(),4.4),('V2 prior deeper',v2d,v2d.P(),5.2)] if u.family=='V2'else [('V3 baseline',v3,v3.P(),5.4),('V3 prior max deeper',v3,replace(v3.P(),tip_extra=7.9),11.9)]
 for name,m,p,straight in existing:
  a0,b0=m.parts(p);h,sh,pi,g,bg,s,drv,heat=m.hardware(p);b=valid(b0.cut(pi).clean())
  place=lambda q:placed(q,p.s+p.n*p.grip,p.n)
  collar=place(probable_lead_envelope(pM));full=place(conservative_envelope(pM))
  g6=m.cyl(p,p.grip,p.grip+pM.length,pM.max_od/2+.8)
  rows.append(dict(source=name,straight_pilot_from_insert_face_mm=straight,actual_insert_rear_straight_margin_mm=straight-pM.length,nominal_screw_engagement_mm=8-p.grip,conservative_full_metal_envelope_case_overlap_mm3=ov(full,b),probable_smooth_lead_case_overlap_mm3=ov(collar,b),full_length_08_insert_wall_pre_cut_missing_mm3=vol(g6.cut(b0)),scope='full metal exterior interference includes intentional heat-set knurl; probable smaller lead overlap detects taper obstruction, not physical force simulation'))
  print(rows[-1],flush=True)
 (d/'existing-alignment-audit.json').write_text(json.dumps(rows,indent=2))
 # One selected local family only. Exact immutable original entry and seat.
 if u.family=='V2':name,m,p0,p1='V2 measured 6mm',v2d,v2d.P(),replace(v2d.P(),insert_len=6.,insert_od=6.01,tip_relief=1.4)
 else:name,m,p0,p1='V3 measured 6mm',v3,v3.P(),replace(v3.P(),insert_len=6.,insert_od=6.01,tip_extra=1.4)
 a0,b0=m.parts(p0);a1,b1=m.parts(p1);assert max(vol(a0.cut(a1)),vol(a1.cut(a0)),vol(b0.cut(b1)),vol(b1.cut(b0)))<1e-8
 h0,sh0,pi0,g0,bg0,s0,drv0,heat0=m.hardware(p0);h,sh,pi,g,bg,s,drv,heat=m.hardware(p1)
 # Pilot diameter identical and actual native first2mm of entry exactly same.
 e=m.cyl(p1,p1.grip-.04,p1.grip+2.,10.);en0=pi0.intersect(e).clean();en1=pi.intersect(e).clean()
 entry=[vol(en0.cut(en1)),vol(en1.cut(en0))];assert max(entry)<1e-8
 aa=valid(a1.cut(h,sh).clean());bb=valid(b1.cut(pi).clean())
 tip=p1.grip+p1.insert_len+1.4
 roof_z=4.25 if u.family=='V2'else 4.35;end=p1.s+p1.n*tip;shell=[]
 for w in (.8,1.2,1.6):
  straight_guard=m.cyl(p1,p1.grip+p1.insert_len,tip,p1.pilot_r+w)
  up=cq.Solid.makeLoft([cq.Wire.makeCircle(p1.pilot_r+w,end,p1.n),cq.Wire.makeCircle(.05+w,end+V(0,0,roof_z+w),V(0,0,1))],ruled=True)
  z=straight_guard.fuse(up).clean().cut(pi).clean()
  shell.append(dict(wall_mm=w,missing_mm3=vol(z.cut(bb))))
 place=lambda q:placed(q,p1.s+p1.n*p1.grip,p1.n)
 collar=place(probable_lead_envelope(pM));full=place(conservative_envelope(pM))
 full_guard=m.cyl(p1,p1.grip,p1.grip+pM.length,pM.max_od/2+.8).cut(full).clean()
 shift=[];v=V(0,1,0)if u.family=='V2'else p1.v
 for u0,v0 in [(-.35,-.35),(-.35,.35),(.35,-.35),(.35,.35),(0.,0.)]:
  off=p1.u*u0+v*v0;t=m.cyl(p1,p1.grip,p1.grip+pM.length,pM.max_od/2+.8,off)
  shift.append(dict(u=u0,v=v0,full_length_guard_missing_before_pilot_mm3=vol(t.cut(b1))))
 rec=dict(candidate=name,actual_insert_len_mm=p1.insert_len,actual_insert_od_mm=p1.insert_od,straight_pilot_from_insert_face_mm=7.4,straight_rear_relief_mm=1.4,nominal_screw_engagement_mm=8-p1.grip,source_entry_directional_difference_mm3=entry,source_unchanged_mate=ov(aa,bb),actual_old_screw_center=ov(s,aa),actual_old_screw_side=ov(s,bb),actual_driver=ov(drv,aa),heater=ov(heat,bb),probable_smooth_lead_case_overlap_mm3=ov(collar,bb),full_length_08_insert_ring_guard_missing_mm3=vol(full_guard.cut(bb)),offset_insert_length_guard=shift,roof_shell_rank=shell,valid_center=aa.isValid(),valid_side=bb.isValid(),scope='native isolated geometry candidate only. Existing physical pilot entrance unchanged. No printed fit, thread, strength or complete keyboard certification.')
 print(rec,flush=True);(d/'measured-local-candidate-audit.json').write_text(json.dumps(rec,indent=2))
 # No print file emitted by this read-only audit. Subsequent owner-approved
 # bounded build must retain witness cuts, exact guard and raw mesh checks.
if __name__=='__main__':main()
