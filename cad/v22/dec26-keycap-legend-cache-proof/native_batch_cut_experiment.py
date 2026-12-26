'''Exact native simultaneous glyph subtraction as an optional batch speedup; must compare both directions against audited samples.'''
from native_legend_inlay import *
import time
rows=[]
for profile,fn,sub in [('standard','standard-cap-poles/standard-v22-transverse-direct.step','standard-U'),('saddle','saddle-cap/transverse-sphere/native-saddle-transverse.step','saddle-LAlt')]:
 cap=load(R.parent/fn);p=R/'inlay-proof'/sub;old=load(p/'cap-with-inlay-recess.step');glyph=[cq.importers.importStep(str(q)).val() for q in sorted(p.glob('*-legend-*.step'))];t=time.monotonic();q=val(cap.cut(*glyph).clean(),'native simultaneous subtraction');duration=time.monotonic()-t; a=old.cut(q);b=q.cut(old);row=dict(profile=profile,valid=q.isValid(),solid_count=len(q.Solids()),old_minus_new=volume(a),new_minus_old=volume(b),difference_valid=a.isValid() and b.isValid(),seconds=duration);rows.append(row);print(row,flush=True);(R/'skin-cache-proof/simultaneous-cut-exact-proof.json').write_text(json.dumps(rows,indent=2))
