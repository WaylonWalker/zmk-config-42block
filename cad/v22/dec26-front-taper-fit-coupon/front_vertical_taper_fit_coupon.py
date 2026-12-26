"""Print-oriented stepped lap taper calibration pairs, generic native CAD (not a full real case).
Same M4×8 SHCS hidden bottom, 6.3×4 insert, 5.5 bearing seat, variant Y/X clearance.
"""
from dataclasses import replace
from front_vertical_world_x_taper import *
import front_vertical_world_x_taper as F
import sys
sys.path.insert(0,'../../integration')
from raw_mesh_audit import mesh_audit
out=Path('front-vertical-taper-fit-coupon');out.mkdir(exist_ok=True)
h,sh,pi,g,bg,screw,driver,heater=[imp(n) for n in ['h','sh','pi','g','bg','screw','driver','heater']]
rows=[]
for clearance in [.15,.25,.35]:
 F.pp=replace(pp,clearance=clearance)
 mb=F.tapered_mask(False);ma=F.tapered_mask(True).cut(bg).clean();stock=T(box(-14,14,-12,12,0,23))
 B0=T(box(.2,14,-12,12,0,23));A0=T(box(-14,-.2,-12,12,0,23))
 b=stock.intersect(B0.fuse(mb).clean()).clean();a=A0.cut(ma).clean()
 # Cover nominal true x split .4mm and actual positive source tapered rail/locater.
 assert a.isValid() and len(a.Solids())==1 and b.isValid() and len(b.Solids())==1
 gm=g.cut(b).Volume();bm=bg.cut(a).Volume();mate=overlaps(a,b)
 assert max(gm,bm,mate)<1e-5,(clearance,gm,bm,mate)
 a=a.cut(h,sh).clean();b=b.cut(pi).clean()
 fit=[overlaps(screw,a),overlaps(screw,b),overlaps(driver,a),overlaps(heater,b),overlaps(a,b)]
 assert max(fit)<1e-5 and a.isValid() and b.isValid() and len(a.Solids())==1 and len(b.Solids())==1
 r=dict(clearance=clearance,fit=fit,guard=[gm,bm],pose=[])
 for dy in [-.15,.15]:
  for dx in [0,.15,.3,.5,1,2]:
   q=b.translate((dx,dy,0));r['pose'].append([dx,dy,overlaps(a,q),overlaps(screw,q)])
 token=f'{round(clearance*100):02d}'
 for name,q in [('center',a),('side',b)]:
  # Translate each to compact positive bed X/Y; no rotation away from original Z-up.
  bb=q.BoundingBox();q=q.translate((-bb.xmin,-bb.ymin,0));fn=out/(token+'-'+name+'.stl');q.exportStl(str(fn),.02,.1);cq.exporters.export(q,str(out/(token+'-'+name+'.step')));r[name+'_raw']=mesh_audit(fn);print(token,name,r[name+'_raw'],flush=True)
 rows.append(r);print('COUPON',r,flush=True)
(out/'report.json').write_text(json.dumps(rows,indent=2))
