from rear_direct_ownership import *
from rear_underside_exact import tear40
out=Path('rear-direct-ownership-adaptive-proof');a=load(out/'center-REVIEW.step');rr,ma,mb,acc,sh,pi,g,bg,screw,driver,heater,_=rear_setup('right');r=R.RearPatch();p=Joint(slope=r.slope,z_cross=r.z,body_z=23,shaft_r=2.5,access_r=4.05,pilot_length=5.7)
# Support-friendly native angled lead-in only BEFORE insert face (actual insert wall retained).
lead=trans(tear40(p,p.insert_face-p.n*4.0,4.0,p.insert_od/2+.15),r.cross_x,r.y,r.yaw)
print('lead tool validity',lead.isValid(),len(lead.Solids()),'insert guard overlap',overlaps(lead,g),flush=True);assert lead.isValid() and len(lead.Solids())==1 and overlaps(lead,g)<1e-5
root=Path('../../porta-geometry');neg=load(Path('../../negative-refinement/v9-final-checkpoint/negative-0.05.step'));ks=[neg.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0)) for k in keys()]
paths=[root/'wiring-native/out'/n for n in ['right-top-row-miter-tool.step','right-row-1-miter-tool.step','right-row-0-miter-tool.step','right-thumb-all-stacked-miter-tool.step','source-front-transverse-groove-tool.step']]+[Path('../../center-regular-u/out/'+n) for n in ['row-0-nominal-center-tool.step','row-1-nominal-center-tool.step','row2-with-source-informed-center-mouth-tool.step']]+[Path('../../center-thumb-u/out/thumb-native-center-tool.step')]+list((root/'wiring-native/out').glob('sketch*-front-access-source-tool.step'))
for path in paths:
 q=cq.importers.importStep(str(path)).val();assert q.isValid();ks.extend(q.Solids())
for q in ks:assert overlaps(lead,q)<1e-5,('lead source void overlap',overlaps(lead,q))
print('source protect passed',len(ks),flush=True)
a=checked_cut(a,lead,'center 40deg insert entry clearance');print('final center fit screw',overlaps(a,screw),'heater',overlaps(a,heater),'driver',overlaps(a,driver),'valid',a.isValid(),'solids',len(a.Solids()),flush=True)
assert max(overlaps(a,screw),overlaps(a,heater),overlaps(a,driver))<1e-5
cq.exporters.export(a,str(out/'center-entry-clearance-REVIEW.step'));cq.exporters.export(lead,str(out/'operand-center-entry-clearance.step'));print('CENTER ENTRY CLEAR PASS',flush=True)
