"""Native conformal shallow multicolor inlay samples.
Actual source-native cap BRep, exact top surface retained: intersector uses
cap volume minus same cap translated downward by depth. No flat overlays.
Per-letter genuine font BRep outlines and separate native color bodies.
"""
from pathlib import Path
from dataclasses import dataclass,asdict
import cadquery as cq,json,math,hashlib,subprocess
V=cq.Vector
R=Path(__file__).resolve().parent
@dataclass(frozen=True)
class Legend:
 text:str
 x:float
 y:float
 max_width:float
 size:float
 color:str
@dataclass(frozen=True)
class Settings:
 depth:float=.32
 # Projection-only proof uses lower left/right. CAD test moves within actual
 # native dish to keep legible letters off peripheral steep walls.
 floor_z:float=3.0
 font:str='DejaVu Sans'
 font_kind:str='bold'
 font_path:str|None=None
def load(p):q=cq.importers.importStep(str(p)).val();assert q.isValid() and len(q.Solids())==1;return q
def volume(s):return sum(q.Volume(1e-8) for q in s.Solids())
def val(s,label):
 assert s.isValid() and len(s.Solids()),(label,s.isValid(),len(s.Solids()))
 return s
def text_solid(l,cap,p):
 size=l.size
 for i in range(15):
  w=cq.Workplane('XY',origin=(0,0,p.floor_z)).text(l.text,size,cap.BoundingBox().zmax-p.floor_z+1,combine=False,font=p.font,fontPath=p.font_path,kind=p.font_kind,halign='center',valign='center').val()
  b=w.BoundingBox()
  if b.xlen<=l.max_width:break
  size*=l.max_width/b.xlen*.99
 return val(w.translate((l.x-(b.xmin+b.xmax)/2,l.y-(b.ymin+b.ymax)/2,0)),'text extrusion'),size
def build(profile,legends,out,p=Settings(),resume=False):
 src={'standard':R/'../standard-cap-poles/standard-v22-transverse-direct.step','saddle':R/'../saddle-cap/transverse-sphere/native-saddle-transverse.step'}[profile]
 cap=load(src);out.mkdir(exist_ok=True,parents=True)
 # Genuine exact difference skin; cache keyed by source bytes/depth. Audited against all five verified sample glyphs.
 cache=R/'skin-cache-proof';cache.mkdir(exist_ok=True);sha=hashlib.sha256(src.read_bytes()).hexdigest();tag=f'{profile}-{p.depth:g}-{sha[:16]}'
 file=cache/(tag+'.step');meta=cache/(tag+'.json')
 if file.exists() and meta.exists():
  m=json.loads(meta.read_text());assert m['source_sha256']==sha and m['depth_mm']==p.depth
  skin0=val(cq.importers.importStep(str(file)).val(),'native source skin cache')
 else:
  skin0=val(cap.cut(cap.translate((0,0,-p.depth))).clean(),'native whole cap skin')
  cq.exporters.export(skin0,str(file));meta.write_text(json.dumps(dict(source_sha256=sha,depth_mm=p.depth,profile=profile,valid=skin0.isValid()),indent=2))
 skin=[];rows=[]
 for i,l in enumerate(legends):
  cached=out/(f'{l.color}-legend-{i}.step')
  if resume and cached.exists():
   part=val(cq.importers.importStep(str(cached)).val(),'existing source-generated native glyph checkpoint')
   glyphs,size=text_solid(l,cap,p)
  else:
   glyphs,size=text_solid(l,cap,p);part=val(skin0.intersect(glyphs).clean(),'native conformal inlay skin intersection')
  # each font outline remains a distinct solid, expected e.g. i-dot.
  expected=len(glyphs.Solids());assert len(part.Solids())==expected,('native glyph component count changed',l.text,expected,len(part.Solids()))
  b=part.BoundingBox();r=dict(legend=asdict(l),actual_font_size_mm=size,solids=len(part.Solids()),expected_font_solids=expected,volume_mm3=volume(part),bbox=[b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax])
  print(profile,r,flush=True)
  assert b.zmin>p.floor_z+1e-4,'inlay touched lower trim boundary'
  for q in skin:assert volume(q.intersect(part))<1e-7,'legend overlap'
  skin.append(part);rows.append(r)
  cq.exporters.export(part,str(out/(f'{l.color}-legend-{i}.step')))
  cq.exporters.export(part,str(out/(f'{l.color}-legend-{i}.stl')),tolerance=.025,angularTolerance=.12)
 # All glyphs pairwise disjoint. Exact simultaneous native Boolean validated 0/0 against both previous audited samples.
 body=val(cap.cut(*skin).clean(),'native simultaneous subtract inlay')
 assert len(body.Solids())==1 and body.isValid()
 # Verify all color bodies lie inside original cap and no overlaps with body.
 ov=[volume(body.intersect(s)) for s in skin]
 outside=[volume(s.cut(cap)) for s in skin]
 delta=volume(cap)-volume(body)-sum(volume(x) for x in skin)
 print('fit',profile,ov,outside,'volume residual',delta,flush=True)
 assert max(ov+outside)<1e-6 and abs(delta)<.01
 cq.exporters.export(body,str(out/'cap-with-inlay-recess.step'))
 cq.exporters.export(body,str(out/'cap-with-inlay-recess.stl'),tolerance=.025,angularTolerance=.12)
 assy=val(cq.Compound.makeCompound([body,*skin]),'native multicolor parts compound');cq.exporters.export(assy,str(out/'cap-native-color-assembly.step'))
 result=dict(status='actual native BRep inlay sample; conformal original top, nominal .32mm depth, no physical/slicer test',profile=profile,settings={**asdict(p),'font_path':Path(p.font_path).name if p.font_path else None},source=src.name,legends=rows,base_valid=body.isValid(),base_solid_count=len(body.Solids()),base_legend_overlap_mm3=ov,legend_outside_original_cap_mm3=outside,volume_conservation_residual_mm3=delta,volume_integration_tolerance=1e-8,scope='source actual original native cap shape; color bodies separated, no planar flatten; hold notes not manufactured in first proof')
 (out/'inlay-audit.json').write_text(json.dumps(result,indent=2))
def main():
 # Real U key: default U, symbols &, numpad 7. Real left saddle LAlt: default L Alt, symbols Tab, numpad transparent.
 build('standard',[Legend('U',0,2.8,12,5,'ivory'),Legend('&',-2.8,-3.2,5.8,3.7,'teal'),Legend('7',2.8,-3.2,5.8,3.7,'amber')],R/'inlay-proof/standard-U',resume=True)
 build('saddle',[Legend('LAlt',0,2.8,12,4.5,'ivory'),Legend('Tab',-2.2,-3.2,7.5,3.6,'teal')],R/'inlay-proof/saddle-LAlt')
def generate_positions(positions,depth=.32,include_holds=False,font='DejaVu Sans',font_kind='bold',outroot=None,font_path=None):
 mapping=json.loads((R/'legends-map.json').read_text())['entries']
 abbrev={'L Shift':'LShft','R Shift':'RShft','L Ctrl':'LCtrl','R Ctrl':'RCtrl','L Alt':'LAlt','R Alt':'RAlt'}
 for idx in positions:
  e=mapping[idx];layers=e['layers'];short=lambda t:abbrev.get(t,t)
  ls=[Legend(short(layers[0]['printed']),0,2.8,12,5,'ivory')]
  # Actual native inlay safe lower placement slightly inside projected concept.
  for k,x,c in [(1,-2.8,'teal'),(2,2.8,'amber')]:
   if layers[k]['printed'] is not None:
    txt=short(layers[k]['printed'])
    # A single lower label can use wider available dish span if alternate is transparent.
    other=layers[3-k]['printed']
    ls.append(Legend(txt,x if other is not None else (x*.7),-3.2,5.8 if other is not None else 7.5,3.7,c))
  if include_holds:
   h=layers[0]['hold']
   if h:ls.append(Legend(h.replace('Layer ','L') if h.startswith('Layer ') else short(h),0,-.1,10,2.5,'ivory-hold'))
   elif layers[0].get('tap_dance'):ls.append(Legend('3x L3',0,-.1,10,2.5,'ivory-hold'))
  out=(outroot or R/'inlay-all-cached')/f'{idx:02}-{e["hand"]}-{e["cad_key"]:02}'
  # Each requested key has its own exact native CAD boolean gate; do not accept if fails.
  build(e['profile'],ls,out,Settings(depth=depth,font=font,font_kind=font_kind,font_path=font_path))
if __name__=='__main__':
 import argparse
 a=argparse.ArgumentParser();a.add_argument('--position',type=int,action='append');a.add_argument('--all',action='store_true');a.add_argument('--depth',type=float,default=.32);a.add_argument('--holds',action='store_true');a.add_argument('--font',default='DejaVu Sans');a.add_argument('--font-kind',default='bold');args=a.parse_args()
 if not .18<=args.depth<=.45:raise ValueError('Native inlay depth limited to .18–.45mm candidate, physical print not certified')
 if args.all or args.position:
  positions=list(range(42)) if args.all else args.position
  assert all(0<=i<42 for i in positions)
  generate_positions(positions,args.depth,args.holds,args.font,args.font_kind)
 else:main()

