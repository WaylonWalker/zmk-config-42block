'''Exact set identity (cap ∩ glyph) − lowered cap = (cap − lowered cap) ∩ glyph. Audit actual sample both directions before batch use.'''
import json,time
from pathlib import Path
from native_legend_inlay import *
out=R/'skin-cache-proof';out.mkdir(exist_ok=True);summary=[]
for profile,fn,sub in [('standard','standard-cap-poles/standard-v22-transverse-direct.step','standard-U'),('saddle','saddle-cap/transverse-sphere/native-saddle-transverse.step','saddle-LAlt')]:
 t=time.monotonic();cap=load(R.parent/fn);below=cap.translate((0,0,-.32));skin=val(cap.cut(below).clean(),'native whole skin');print('SKIN',profile,len(skin.Solids()),time.monotonic()-t,flush=True)
 cq.exporters.export(skin,str(out/(profile+'-skin.step')))
 rows=[];report=json.loads((R/'inlay-proof'/sub/'inlay-audit.json').read_text())
 for i,a in enumerate(report['legends']):
  l=Legend(**a['legend']);glyphs,size=text_solid(l,cap,Settings());old=load(R/'inlay-proof'/sub/f'{l.color}-legend-{i}.step') if a['solids']==1 else cq.importers.importStep(str(R/'inlay-proof'/sub/f'{l.color}-legend-{i}.step')).val()
  t=time.monotonic();part=val(skin.intersect(glyphs).clean(),'skin cached direct intersection');secs=time.monotonic()-t
  A=old.cut(part);B=part.cut(old);row=dict(text=l.text,valid=part.isValid(),expected=len(glyphs.Solids()),solids=len(part.Solids()),old_minus_new=volume(A),new_minus_old=volume(B),differences_valid=A.isValid() and B.isValid(),seconds=secs);rows.append(row);print('GLYPH',profile,row,flush=True)
 summary.append(dict(profile=profile,skin_valid=skin.isValid(),glyphs=rows));(out/'skin-cache-exact-proof.json').write_text(json.dumps(summary,indent=2))
