"""Select actual native CAD assets with explicit part provenance and review stage.
Exploded transforms are visualization-only; world geometry stays unchanged.
"""
import argparse,json,hashlib,math
from pathlib import Path
root=Path(__file__).resolve().parents[2]
here=Path(__file__).resolve().parent
def rel(p):return str(Path(p).resolve().relative_to(root))
def hashfile(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for x in iter(lambda:f.read(1024*1024),b''):h.update(x)
 return h.hexdigest()
def main():
 a=argparse.ArgumentParser()
 a.add_argument('--left',default='porta-geometry/rim-chamfer-proof/left-rim-chamfer-v1.stl');a.add_argument('--right',default='porta-geometry/rim-chamfer-proof/right-rim-chamfer-v1.stl')
 a.add_argument('--center',default='center-seam-negatives/out/center-native-equivalent-rim-RAW-REVIEW.stl')
 a.add_argument('--plate-left',default='broad-plate-native/out-clips/plate-0.step');a.add_argument('--plate-right',default='broad-plate-native/out-clips/plate-1.step')
 a.add_argument('--nrf',default='right-controller/positive-holder/out-v4-fit/nrf-holder-native-positioned.stl')
 a.add_argument('--nrf-pose',choices=('holder-aligned','historical'),default='holder-aligned');a.add_argument('--nrf-envelopes',action='store_true');a.add_argument('--direct-hardware',action='store_true');a.add_argument('--stage',default='Partial assembly review — plate blanks, no complete fastener integration')
 args=a.parse_args()
 rows=[];cache=here/'scene-meshes';cache.mkdir(exist_ok=True)
 def add(label,path,rgb,pose=(0,0,0),yaw=0,explode=(0,0,0),scope='native part',stage='hardware'):
  path=Path(path);path=path if path.is_absolute() else root/path
  if not path.exists():raise FileNotFoundError(path)
  source=path
  if path.suffix.lower()=='.step':
   import cadquery as cq
   sha=hashfile(path)[:12];path=cache/(path.stem+'-'+sha+'.stl')
   if not path.exists():
    s=cq.importers.importStep(str(source)).val();assert s.isValid()
    cq.exporters.export(s,str(path),tolerance=.06,angularTolerance=.15)
  rows.append(dict(label=label,source=rel(source),source_sha256=hashfile(source),mesh=rel(path),rgb=rgb,pose=pose,yaw=yaw,explode=explode,scope=scope,stage=stage))
 def side(hand):return -29 if hand=='left' else 29
 add('Left case',args.left,(87,154,165),explode=(-29,0,0),scope='native latest supplied side geometry',stage='case')
 add('Center case',args.center,(92,108,121),scope='native center candidate; current completeness determined by supplied source',stage='case')
 add('Right case',args.right,(87,154,165),explode=(29,0,0),scope='native latest supplied side geometry',stage='case')
 caps=json.loads((here.parent/'full-native-42-studio/cap-layout.json').read_text())['placements']
 for p in caps:
  prof=p['profile']
  path='standard-cap-poles/standard-v22-transverse-direct.stl' if prof=='standard' else 'saddle-cap/transverse-sphere/native-saddle-transverse.stl'
  add(f"{p['hand']} {p['key']} {prof} cap",path,(223,204,171) if prof=='standard' else (211,151,71),pose=(p['x'],p['y'],p['z']),yaw=p['rotation'],explode=(side(p['hand']),0,127),scope='native cap; Z17 provisional unverified installed datum',stage='caps')

 # Source-native detailed recovered switch and socket positive materials. Actual source
 # 12 and 7 BRep component solids respectively; material group is only display grouping.
 m=json.loads((root/'recovered-positive-hardware/out/mx-native-manifest.json').read_text());refined=json.loads((root/'recovered-positive-hardware/out/socket-refined/socket-refined-manifest.json').read_text())
 for p in caps:
  for name,z,stage,e in [('mx-switch',0,'switches',61),('durock-socket',1.8,'sockets',-40)]:
   for a in (m[name]['assets'] if name=='mx-switch' else refined['assets']):
    rgb=a['rgb'];rgb=[max(x,85) for x in rgb] if a['material']=='socket' else rgb
    add(f"{p['hand']} {p['key']} {name} {a['material']}",'recovered-positive-hardware/out/'+('socket-refined/' if name=='durock-socket' else '')+a['file'],rgb,pose=(p['x'],p['y'],z),yaw=p['rotation'],explode=(side(p['hand']),0,e),scope='Native detailed MX old positive or clearance-refined Durock-compatible positive; intact retained core and switch-pin/clip fit conflicts unresolved',stage=stage)
 add('Left underside plate',args.plate_left,(118,133,149),explode=(-34,0,-155),scope='source native cover; plate final features only if supplied verified CAD',stage='plates')
 add('Right/center underside plate',args.plate_right,(118,133,149),explode=(34,0,-155),scope='source native cover; plate final features only if supplied verified CAD',stage='plates')
 # Real door native local frame to original center frame, verified authored transform.
 add('Battery door M4×8 candidate','center-battery/door-variant-v2/door.step',(121,185,172),pose=(0,25,1),yaw=-90,explode=(0,0,-92),scope='native door redesign local proof; not integrated entire center')
 add('Door screw envelope M4×8 local proof','center-battery/door-variant-v2/screw-envelope.step',(206,207,220),pose=(0,25,1),yaw=-90,explode=(0,0,-103),scope='native unthreaded envelope from local door proof')
 add('Reset holder candidate','reset-hardware/out/reset-holder-installed.stl',(119,210,205),explode=(0,0,-92),scope='native measured positive; lobe blend missing')
 add('Reset switch body envelope','reset-hardware/out/reset-button-body-envelope.stl',(187,143,224),explode=(0,0,-80),scope='unconfirmed purchased body envelope')
 add('Reset actuator stem envelope','reset-hardware/out/reset-button-stem-envelope.stl',(213,167,94),explode=(0,0,-100),scope='unconfirmed purchased actuator envelope')
 add('Power holder','power-holder/out/power-holder-installed.stl',(124,212,205),explode=(0,-18,-86),scope='native original positive holder')
 add('Power textured grip','power-holder/out/power-grip-installed.stl',(218,169,87),explode=(0,-28,-85),scope='native original grip interpretation')
 add('Power switch body envelope','power-holder/out/power-switch-body-envelope.stl',(187,143,224),explode=(0,-11,-79),scope='unconfirmed purchased slide-switch envelope')
 add('nRF holder candidate',args.nrf,(126,198,180),explode=(29,0,-90),scope='native holder, purchased PCB absent')

 # Source-native PCB with full holes/pads/USB/chips, not a generic block.
 # Retain source dimensions; actual holder alignment is separate auditable review candidate.
 ctrl=json.loads((root/'recovered-positive-hardware/out/nrf-v2-refined/nrf-v2-manifest.json').read_text())
 for a in ctrl['assets']:
  add('Refined detailed nRF '+a['material'],'recovered-positive-hardware/out/nrf-v2-refined/'+a['installed_file'],a['rgb'],explode=(29,0,-75),scope='manufacturer-photo-informed nice!nano v2 native representation, exact native holder/cavity zero overlap at current pose, no OEM or physical fit cert')
 add('Battery envelope','center-battery/envelope-review/battery-envelope-positioned.stl',(143,157,173),explode=(0,0,-64),scope='native cavity constrained 30×48×7 illustrative R3 battery envelope, no OEM chemistry or size claim')
 if args.direct_hardware:
  for hand,sign in [('left',-1),('right',1)]:
   for station in ('front','rear'):
    for kind in ('m4x8-socket-head','insert-envelope'):
     add(hand+' '+station+' '+kind,here/'hardware'/f'{hand}-{station}-{kind}.stl',(211,217,225) if kind.startswith('m4') else (225,164,74),explode=(sign*40,0,-88 if kind.startswith('m4') else -64),scope='native screw/insert envelope at exact direct station; full installed fit requires report')
 prep=dict(stage=args.stage,assets=rows,assembly_warning='Exploded displacements visual only; no physical assembly/travel/clearance or print-ready claim. Native old switch/socket/PCB positives are detailed approximations. Exact purchased hardware, physical fit/knockout preparation/wiring unverified. Current CAD proxy interference known. Image uses native geometry; no original CAD imported.')
 (here/'exploded-scene.json').write_text(json.dumps(prep,indent=2))
 for name,groups in [('full',['case','caps','switches','sockets','plates','hardware']),('bottom',['case','sockets','plates','hardware']),('hardware',['hardware'])]:
  lines=[]
  for p in rows:
   if p['stage'] not in groups:continue
   move=[x+y for x,y in zip(p['pose'],p['explode'])]
   lines.append(' '.join(map(str,[root/p['mesh'],*p['rgb'],*move,p['yaw']])))
  (here/(name+'.txt')).write_text('\n'.join(lines)+'\n')
 print('Prepared',len(rows),'actual native asset instances, stage:',args.stage)
if __name__=='__main__':main()
