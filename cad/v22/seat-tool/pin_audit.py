import cadquery as cq,json
from pathlib import Path
r=cq.importers.importStep('key-tool-hot-swap.step').solids().val();out={}
for p in sorted(Path('pin-features').glob('*.step')):
 if 'compound' in p.name:continue
 a=cq.importers.importStep(str(p)).solids().val();assert a.isValid();out[p.stem]={'volume_mm3':a.Volume(),'outside_original_negative_mm3':a.cut(r).Volume()}
print(json.dumps(out,indent=2));Path('pin-feature-audit.json').write_text(json.dumps(out,indent=2)+'\n')
