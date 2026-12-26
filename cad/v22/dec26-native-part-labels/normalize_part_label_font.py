"""Explicit deterministic native TrueType vector contour union for actual ID strings.
Output font is a derived vector file, not a replacement face or raster trace.
"""
import argparse,json
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.ttLib.removeOverlaps import removeOverlaps
from part_label import LabelSpec,validate_spec,lines_for,font_record,sha,check

def normalize(source,output,family,texts):
    combined=' '.join(texts);record=font_record(source,family,combined)
    check(not output.exists() and not output.with_suffix('.json').exists(),'refuse to overwrite normalized font or manifest')
    f=TTFont(source,recalcTimestamp=False);glyphs=sorted(set(record['glyph_names']))
    removeOverlaps(f,glyphNames=glyphs,removeHinting=True,ignoreErrors=False)
    output.parent.mkdir(parents=True,exist_ok=True);f.save(output);f.close()
    derived=font_record(output,family,combined);check(derived['glyph_names']==record['glyph_names'],'vector union changed Unicode mapping')
    meta=dict(source_font_sha256=record['source_sha256'],derived_font_sha256=derived['source_sha256'],glyph_names=glyphs,source=family,method='fontTools removeOverlaps via Skia PathOps, exact original vector filled contour union, no raster tracing or font substitution')
    output.with_suffix('.json').write_text(json.dumps(meta,indent=2)+'\n')
    return meta

def main():
    a=argparse.ArgumentParser();a.add_argument('--font',type=Path,required=True);a.add_argument('--out',type=Path,required=True);a.add_argument('--spec',type=Path,nargs='+',required=True);u=a.parse_args()
    specs=[LabelSpec(**json.loads(p.read_text())) for p in u.spec];family=specs[0].font_family;check(all(s.font_family==family for s in specs),'one actual source font per normalization')
    texts=[]
    for s in specs:
        t,_=validate_spec(s);texts.extend(x[0] for x in lines_for(s,t))
    print(normalize(u.font,u.out,family,texts))
if __name__=='__main__':main()
