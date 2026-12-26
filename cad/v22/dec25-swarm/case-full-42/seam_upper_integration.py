"""Native exact-layout upper-seat cases, actual native curved seam.
Run seam_native.py first to generate source-native stock intermediate STEP parts.
This is not an imported original: only our source-generated stock is read.
"""
import cadquery as cq,json,argparse
from pathlib import Path
from layout_exact import build as layout
from seat_upper import build as upper
def main(side):
    R=Path(__file__).resolve().parent;out=R/'seam-upper-proof';out.mkdir(exist_ok=True)
    native=R/'seam-proof'/f'{side}-stock.step'
    assert native.exists(),'Run seam_native.py first'
    solids=cq.importers.importStep(str(native)).solids().vals(); assert len(solids)==1 and solids[0].isValid()
    body=solids[0];tool=upper();rows=[]
    for i,k in enumerate(layout()):
        t=tool.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0))
        if side=='left':t=t.mirror('YZ')
        before=body.Volume()
        body=body.cut(t).clean()
        row=dict(side=side,key=i+1,valid=body.isValid(),solids=len(body.Solids()),removed_mm3=before-body.Volume(),remaining_mm3=body.Volume())
        rows.append(row);print(row,flush=True)
        (out/f'{side}-cuts-progress.json').write_text(json.dumps(rows,indent=2))
        assert row['valid'] and row['solids']==1 and row['removed_mm3']>0,row
    step=out/f'{side}-exact-seam-upper.step';stl=out/f'{side}-exact-seam-upper.stl'
    cq.exporters.export(body,str(step));cq.exporters.export(body,str(stl),tolerance=.03,angularTolerance=.15)
    ss=cq.importers.importStep(str(step)).solids().vals();assert len(ss)==1 and ss[0].isValid()
    (out/f'{side}-exact-seam-upper-proof.json').write_text(json.dumps(dict(status='native upper seats and actual source seam only',side=side,cuts=rows,reload_valid=True,final_faces=len(body.Faces()),volume_mm3=body.Volume()),indent=2))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('side',choices=['left','right']);main(ap.parse_args().side)
