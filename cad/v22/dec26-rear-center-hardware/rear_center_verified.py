"""Reproduce verified actual native RIGHT REAR CENTER half of direct M4×8 joint.
Requires project native source modules and exact source checkpoints named in README.
Does NOT build/approve counterpart side or whole three-part assembly.
"""
from rear_direct_ownership import context,checked_add,checked_cut,strictvol
from integrate_full_direct import *
from rear_underside_exact import tear40
from pathlib import Path
# Native project source contexts as of this bounded proof. Do not substitute later
# source body paths without separately replaying key/route/guard/conservation gates.
os.environ['M4_CENTER']='../../center-thumb-u/out/center-u-m4-thumb-review.step'
os.environ['M4_RIGHT']='../../porta-geometry/wiring-native/out/right-regular-thumb-stacked-miter.step'
def addparts(host,source,label):
    pending=list(source.Solids())
    while pending:
        i=max(range(len(pending)),key=lambda i:overlaps(host,pending[i]));q=pending.pop(i);host=checked_add(host,q,label);assert host.isValid() and len(host.Solids())==1
    return host

def main():
    a,b,rr,ma,mb,gaptool,gap,acc,sh,pi,g,bg,screw,driver,heater,relief=context()
    ac,bc=intersect(a,rr),intersect(b,rr);ab,ba=intersect(ac,mb),intersect(bc,ma)
    a=checked_cut(a,ab,'actual center ownership removal');assert len(a.Solids())==1
    assert overlaps(g,mb)<1e-5
    a=checked_add(a,g,'native full positive insert guard');assert len(a.Solids())==1
    ga=intersect_safe(gap,ma)
    if ga:a=addparts(a,ga,'center source slit restore')
    a=addparts(a,ba,'center source side ownership addition')
    center_gap=clean_cut(gaptool,g);a=checked_cut(a,center_gap,'center scarf gap excluding full insert boss')
    assert g.cut(a).Volume()<1e-5 and len(a.Solids())==1
    a=checked_cut(a,pi,'actual 40deg angled pilot')
    r=R.RearPatch();p=Joint(slope=r.slope,z_cross=r.z,body_z=23,shaft_r=2.5,access_r=4.05,pilot_length=5.7)
    lead=trans(tear40(p,p.insert_face-p.n*4.0,4.0,p.insert_od/2+.15),r.cross_x,r.y,r.yaw)
    assert lead.isValid() and len(lead.Solids())==1 and overlaps(lead,g)<1e-5
    root=Path('../../porta-geometry');neg=load(Path('../../negative-refinement/v9-final-checkpoint/negative-0.05.step'));ks=[neg.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0)) for k in keys()]
    paths=[root/'wiring-native/out'/n for n in ['right-top-row-miter-tool.step','right-row-1-miter-tool.step','right-row-0-miter-tool.step','right-thumb-all-stacked-miter-tool.step','source-front-transverse-groove-tool.step']]+[Path('../../center-regular-u/out/'+n) for n in ['row-0-nominal-center-tool.step','row-1-nominal-center-tool.step','row2-with-source-informed-center-mouth-tool.step']]+[Path('../../center-thumb-u/out/thumb-native-center-tool.step')]+list((root/'wiring-native/out').glob('sketch*-front-access-source-tool.step'))
    for path in paths:q=cq.importers.importStep(str(path)).val();assert q.isValid();ks.extend(q.Solids())
    assert all(overlaps(lead,q)<1e-5 for q in ks)
    a=checked_cut(a,lead,'40deg insert entry clearance before positive guard face')
    fits=dict(screw=overlaps(a,screw),heater=overlaps(a,heater),driver=overlaps(a,driver));assert max(fits.values())<1e-5 and a.isValid() and len(a.Solids())==1
    out=Path('rear-center-verified-output');out.mkdir(exist_ok=True);cq.exporters.export(a,str(out/'center-REVIEW.step'));a.exportStl(str(out/'center-RAW-REVIEW.stl'),.025,.1)
    print('ACTUAL BOUNDED CENTER HARDWARE FIT',fits)
if __name__=='__main__':main()
