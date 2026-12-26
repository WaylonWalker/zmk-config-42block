"""Proof of reusable cutter placement and Boolean subtraction, not finished keyboard.
Input layout is explicit key positions/rotations; user case blank can be substituted.
No original cutter/case STEP imported. Upper switch seat only.
"""
import cadquery as cq, json, argparse,time
from pathlib import Path
from seat_upper import Seat,build
def cutters(keys,p=Seat()):
    base=build(p)
    for k in keys:
        s=base
        if k.get('mirror_x',False):s=s.mirror('YZ')
        s=s.rotate((0,0,0),(0,0,1),float(k.get('rotation',0)))
        yield s.translate((float(k['x']),float(k['y']),float(k.get('z',0))))
def cut_seats(blank,keys,p=Seat()):
    steps=[]
    for i,tool in enumerate(cutters(keys,p)):
        before=blank.Volume()
        result=blank.cut(tool).clean()
        assert result.isValid() and len(result.Solids())==1,f'key {i+1} invalid'
        after=result.Volume()
        assert before-after>1e-4,f'key {i+1} did not cut material'
        steps.append({'index':i+1,'removed_mm3':before-after})
        blank=result
    return blank,steps
def main():
    ap=argparse.ArgumentParser();ap.add_argument('layout');ap.add_argument('--hand',default='right');ap.add_argument('--out',default='proof-case');args=ap.parse_args()
    keys=json.loads(Path(args.layout).read_text())[args.hand]
    # Rectangular demonstration at the original upper seat height. Not a reconstructed case.
    xmin=min(k['x'] for k in keys)-15;xmax=max(k['x'] for k in keys)+15
    ymin=min(k['y'] for k in keys)-15;ymax=max(k['y'] for k in keys)+15
    p=Seat();blank=cq.Solid.makeBox(xmax-xmin,ymax-ymin,p.cap_bottom-p.switch_bottom,cq.Vector(xmin,ymin,p.switch_bottom))
    result,steps=cut_seats(blank,keys,p);cq.exporters.export(result,args.out+'.step')
    report={'status':'PROOF_ONLY','keys':len(keys),'valid':result.isValid(),'solids':len(result.Solids()),'case_blank':'simple rectangular native solid','lower_socket_and_wiring':'not implemented','cuts':steps}
    print(json.dumps(report,indent=2),flush=True);Path(args.out+'.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':main()
