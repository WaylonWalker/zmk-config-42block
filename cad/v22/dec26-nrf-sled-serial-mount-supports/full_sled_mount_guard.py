from socket_sled_native_v2 import *
import json
D=R/'full-mount-successor'
def ld(p):return cq.importers.importStep(str(p)).val()
def v(q):return sum(s.Volume() for s in q.Solids())
def co(a,b):return v(a.intersect(b))
old=ld(S/'macro15/narrow-merged/reset-harness-successor/case.step');new=ld(D/'case.step')
local=ld(R/'out-capture-gap-v2/sled-M4-reinforced-case-crop.step')
crop=box(-60,-13,-97,-38,0,18)
# Exact original local case crop audit known from V2 proof; full successor
# uses identical native tools, compare the actual local volumes.
a=new.intersect(crop)
r={'scope':'full native serial case actual local equivalence to V2 mount proof; no global collision/crossing claim','actual_new_volume':new.Volume(),'old_volume':old.Volume(),'local_new_minus_review':v(a.cut(local)),'local_review_minus_new':v(local.cut(a))}
print(r,flush=True);(D/'full-mount-local-equivalence.json').write_text(json.dumps(r,indent=2))
