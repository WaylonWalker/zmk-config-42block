"""Lightweight actual TTF glyph outline screen at equal physical capital height.
No product body builds, no font substitution or raster-traced geometry.
"""
import argparse,json
from pathlib import Path
from part_label import flat_outline,prism,projected_screen,font_record,sha
TEXTS=['TMK-9005','R01 NOM .25 C','R01 -0.10 .15 C','R01 +0.10 .35 C']
def main():
    a=argparse.ArgumentParser();a.add_argument('--jost',type=Path,required=True);a.add_argument('--dejavu',type=Path,required=True);a.add_argument('--out',type=Path,required=True);a.add_argument('--jost-normalized',type=Path);a.add_argument('--normalization-meta',type=Path);u=a.parse_args()
    fs=[('DejaVu Sans Bold','DejaVu Sans',u.dejavu),('Jost Bold','Jost',u.jost)]
    reference=flat_outline(u.dejavu,6.4,TEXTS[0],.8).BoundingBox().ylen
    result=[]
    if u.jost_normalized or u.normalization_meta:
        assert u.jost_normalized and u.normalization_meta
        normalized=json.loads(u.normalization_meta.read_text())
        assert normalized['source_font_sha256']==sha(u.jost) and normalized['derived_font_sha256']==sha(u.jost_normalized)
        fs.append(('Jost Bold (explicit verified vector union)','Jost',u.jost_normalized))
    for name,family,fp in fs:
        meta=font_record(fp,family,' '.join(TEXTS),u.jost,u.normalization_meta) if u.jost_normalized and fp==u.jost_normalized else font_record(fp,family,' '.join(TEXTS))
        try:nom=6.4*reference/flat_outline(fp,6.4,TEXTS[0],.8).BoundingBox().ylen
        except Exception as exc:
            result.append(dict(font=name,source=meta,passed=False,error=str(exc),scope='direct original outline rejected, not substituted silently'))
            print(name,'DIRECT OUTLINE REJECT',str(exc),flush=True);continue
        row=dict(font=name,source=meta,normalization=(normalized if u.jost_normalized and fp==u.jost_normalized else None),nominal_size_mm=nom,equal_reference_height_mm=reference,tracking_mm=.8,lines=[])
        for text in TEXTS:
            try:
                g=flat_outline(fp,nom,text,.8);b=g.BoundingBox();screen=projected_screen(prism(g,.55,-.45),[.4,.8],strict=False)
                line=dict(text=text,width_mm=b.xlen,height_mm=b.ylen,passed=screen['passed'],screen=screen)
            except Exception as exc:line=dict(text=text,passed=False,error=str(exc))
            row['lines'].append(line);print(name,text,line['passed'],line.get('width_mm'),flush=True)
        result.append(row); # Incremental evidence checkpoint.
        u.out.write_text(json.dumps(dict(scope='actual native planar font outlines and per-glyph projection only; no physical print or labeled part proof',fonts=result),indent=2)+'\n')
if __name__=='__main__':main()
