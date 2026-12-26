"""Actual source-cover retained reset locator: tool access, axial/rotational
play and real capture; no extra internal screw or flexible snap assumption."""
from pathlib import Path
import cadquery as cq,json,math
V=cq.Vector;R=Path(__file__).resolve().parent;D=R/'mechanical-assembly-review';O=D/'internal-m4-native-candidate'
def ld(p):return cq.importers.importStep(str(p)).val()
def vol(q):return sum(x.Volume()for x in q.Solids())
def co(a,b):return vol(a.intersect(b))if a.Solids()and b.Solids()else 0.
C=ld(R/'narrow-merged/reset-harness-successor/case.step');clip=cq.Solid.makeBox(30,25,20,V(-25,-93,0));case=C.intersect(clip)
h=ld(O/'reset-indexing-ear-screwless-holder.step');cover=ld(O/'reset-cover-positive-capture.step');A=R/'narrow-merged/complete'
stem=ld(A/'reset_stem_placeholder-positive-REVIEW.step')
r={'scope':'actual current reset-harness case native source locator and new captured cover. No independent screw, no flex assumed. Source switch envelope representative, actual reset probe test required.'}
r['vertical_play_samples']=[]
for dz in [-.2,-.1,0,.1,.2,.3,.4,.5,.6,.75,1,1.5]:
 q=h.translate((0,0,dz));r['vertical_play_samples'].append({'dz_mm':dz,'case_overlap_mm3':co(q,case),'cover_overlap_mm3':co(q,cover)})
r['lateral_play_samples']=[]
for dx,dy in [(.1,0),(.2,0),(.3,0),(-.1,0),(-.2,0),(-.3,0),(0,.1),(0,.2),(0,.3),(0,-.1),(0,-.2),(0,-.3)]:
 q=h.translate((dx,dy,0));r['lateral_play_samples'].append({'dx':dx,'dy':dy,'case_overlap_mm3':co(q,case),'cover_overlap_mm3':co(q,cover)})
r['yaw_samples']=[]
for a in [-3,-2,-1,1,2,3]:
 q=h.rotate((-5,-80.5,0),(-5,-80.5,1),a);r['yaw_samples'].append({'degrees':a,'case_overlap_mm3':co(q,case)})
r['approximate_flat_capture_contact_area_mm2']=co(h.translate((0,0,-.01)),cover)/.01
# Actual ordinary probe approach to source representative stem at below0:
# dimensioned physical reset actuator still not measured.
r['tool_approach']=[]
for radius in [1.,1.5,2.]:
 q=cq.Solid.makeCylinder(radius,2.7,V(-5,-80.5,-3));s=cq.Solid.makeCylinder(radius,3.05,V(-5,-80.5,-3))
 r['tool_approach'].append({'probe_d_mm':2*radius,'cover_overlap_mm3':co(q,cover),'holder_overlap_mm3':co(q,h),'at_stem_contact_mm3':co(s,stem)})
(D/'reset-cover-capture-motion.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2),flush=True)
