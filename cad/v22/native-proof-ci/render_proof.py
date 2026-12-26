"""Standardized engineering views from actual generated artifact STL meshes."""
from pathlib import Path
import argparse, json, shutil, subprocess, sys, tempfile, importlib.util
from PIL import Image,ImageDraw,ImageFont
HERE=Path(__file__).resolve().parent
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
 inp=a.input.resolve();out=a.output.resolve();out.mkdir(parents=True,exist_ok=True)
 meta=[json.loads((inp/f'{x}-build-metadata.json').read_text()) for x in ('left','center','right')]
 assert len({m['scope'] for m in meta})==1 and len({m['source_commit'] for m in meta})==1
 scope=meta[0]['scope'];commit=meta[0]['source_commit'];n=meta[0]['lower_keys_per_side']
 routes=scope=='full' and all(m.get('routing_stage')=='regular and stacked thumb' for m in (meta[0],meta[2]))
 counts={x:json.loads((inp/f'{x}-raw-mesh.json').read_text())['triangles'] for x in ('left','center','right')}
 with tempfile.TemporaryDirectory(prefix='native-proof-render-') as tmp:
  w=Path(tmp);eng=w/'engineering';eng.mkdir()
  subprocess.run(['g++','-O3','-std=c++17',str(HERE/'raster.cpp'),'-o',str(w/'raster')],check=True)
  files=[inp/f'{x}.stl' for x in ('left','right','center')]
  optional=[inp/f'power-{x}-installed.stl' for x in ('holder','grip')]
  files.extend(p for p in optional if p.is_file())
  subprocess.run([str(w/'raster'),*map(str,files)],cwd=eng,check=True)
  views=[]
  for view,title in [('top','TOP'),('bottom','UNDERSIDE'),('iso','ISOMETRIC')]:
   im=Image.open(eng/f'proof-{view}.ppm').convert('RGB')
   banner=Image.new('RGB',(im.width,im.height+126),'#101b27')
   d=ImageDraw.Draw(banner);f=lambda n,b=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
   d.text((32,14),f'PORTA JOHN · {title} · NATIVE SOURCE PROOF',font=f(28,True),fill='#8de7d1')
   d.text((32,54),f'{42} upper seats / {2*n} full lower cuts / native crossover center · {scope.upper()} · {commit[:12]}',font=f(23),fill='#edf6fa')
   d.text((32,88),('Actual STL · native regular + thumb route cuts · hardware/assembly not complete' if routes else 'Actual unmodified STL · no manufacturing certification · not all hardware/wires integrated'),font=f(21),fill='#b9cdd9')
   banner.paste(im,(0,126));banner.save(out/f'{view}.png',optimize=True);views.append(banner)
  # True diagnostic section through right key one, not an exported CAD cut.
  shutil.copy2(inp/'right.stl',w/'right-native-v9a.stl')
  layout=HERE.parent/'dec25-swarm'/'case-full-42'/'layout_exact.py'
  spec=importlib.util.spec_from_file_location('proof_layout',layout);mod=importlib.util.module_from_spec(spec);sys.modules[spec.name]=mod;spec.loader.exec_module(mod)
  key=dict(mod.build()[0]);key.update(hand='right',key=1);(w/'cap-layout.json').write_text(json.dumps({'placements':[key]}))
  subprocess.run([sys.executable,str(HERE/'section.py')],cwd=eng,check=True)
  copy=eng/'portajohn-v9a-native-section-proof.png';shutil.copy2(copy,out/'switch-section.png')
  shutil.copy2(eng/'section-proof.json',out/'switch-section.json')
  # Compact single sheet plus individual full-resolution images.
  top,bottom=[v.resize((800,int(v.height*.5)),Image.Resampling.LANCZOS) for v in views[:2]]
  iso=views[2].resize((1200,int(views[2].height*.75)),Image.Resampling.LANCZOS)
  sheet=Image.new('RGB',(1632,top.height+iso.height+52),'#101b27')
  sheet.paste(top,(8,8));sheet.paste(bottom,(824,8));sheet.paste(iso,(216,top.height+36))
  sheet.save(out/'proof-sheet.png',optimize=True)
  (out/'render-metadata.json').write_text(json.dumps(dict(source_commit=commit,scope=scope,routing_stage='both regular and thumb' if routes else 'baseline',counts=counts,actual_stl_inputs=[p.name for p in files],standard_views=['top','bottom','iso','switch-section'],limitations='native proof only; full crossing/slicer/assembly fit not certified'),indent=2))
if __name__=='__main__':main()
