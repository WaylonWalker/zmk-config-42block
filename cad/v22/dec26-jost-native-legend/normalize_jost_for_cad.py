"""Normalize only overlapping TrueType filled contours before native CAD extrusion.
Jost source, not font substitution. Original font preserved and hash verified.
No raster outlines or mesh repair. Keep this derived font local; do not commit it.
"""
import argparse,hashlib,json
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.ttLib.removeOverlaps import removeOverlaps
EXPECTED='91be837d35c480fed6cf2eeab95f78f5d868dbce9bdfcbfcc065bd053be47f1b'
def main():
 a=argparse.ArgumentParser();a.add_argument('--font',type=Path,required=True);a.add_argument('--map',type=Path,required=True);a.add_argument('--out',type=Path,required=True);a=a.parse_args()
 sha=hashlib.sha256(a.font.read_bytes()).hexdigest();assert sha==EXPECTED,('Jost source SHA mismatch',sha)
 f=TTFont(a.font,recalcTimestamp=False)
 m=json.loads(a.map.read_text());labels=[l['printed'] for e in m['entries'] for l in e['layers'] if l['printed'] is not None]
 chars=set(''.join(labels)+'LShftRShftLCtrlRCtrlLAltRAlt')
 cm=f.getBestCmap();assert all(ord(c) in cm for c in chars)
 glyphs=sorted(set(cm[ord(c)] for c in chars))
 removeOverlaps(f,glyphNames=glyphs,removeHinting=True,ignoreErrors=False)
 a.out.parent.mkdir(exist_ok=True,parents=True);f.save(a.out)
 proof=dict(source_font_sha256=sha,derived_font_sha256=hashlib.sha256(a.out.read_bytes()).hexdigest(),glyph_names=glyphs,source='Jost 700 Bold actual TrueType source',method='fontTools removeOverlaps, Skia PathOps nonzero vector filled-contour union, no raster tracing or font substitution')
 a.out.with_suffix('.json').write_text(json.dumps(proof,indent=2));print(proof,flush=True)
if __name__=='__main__':main()
