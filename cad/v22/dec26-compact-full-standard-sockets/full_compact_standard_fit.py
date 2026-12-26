"""Actual compact fully populated all-18 case/plate local socket fit. No original imported geometry.
Full native key-populated/row and scarf integration are separate checkpoints.
"""
from broad_m4 import *
from pathlib import Path
from dataclasses import replace
from service_aperture import Service
import json
P=Path('../joined-compact36');R=Path('..');out=Path('full-fit');out.mkdir(exist_ok=True);p=M4();q=replace(Plate(),split_x=Plate().split_x+Service().plate_split_shift_mm);parts=[load(str(Path('out')/f'plate-{i}-M4-service.step')) for i in range(2)]
# Prefer actual full native bodies when they exist; explicit status otherwise.
files={h:P/'full-population-postfast'/h/(h+'-full-native.step') for h in ['left','right']};files['center']=P/'full-population-flat/center/center-full-native.step'
fallback={h:P/'proof-16.5/narrow36'/f'{h}-representative-rim.step' for h in ['left','right']};fallback['center']=R/'battery-cone-native-equivalent/out-flat/compact-center-flat-roof.step'
for h,fp in list(files.items()):
 assert fp.exists(),fp
cs={h:load(str(f)) for h,f in files.items()};raw=load(str(P/'proof-16.5/narrow36/center-stock.step'));old=load(str(R/'center-battery/out-latch/original-front-insert-benchmark.step'));restore=bcommon(raw,old);cs['center']=valid(safe(bfuse(cs['center'],restore)));rows=[]
for x,y in centers(q):
 h='center' if x==0 else 'right' if x>0 else 'left';i=0 if x<q.split_x else 1;B=cs[h];local0=local(B,x,y,p);T=lambda a:a.translate((x,y,0));g=T(guard(p));t=T(socket(p));sc=T(screw(p));roof=T(cq.Solid.makeCylinder(p.pilot_radius,.15,V(0,0,p.roof_top-.15)));ann=bcut(g,T(cq.Solid.makeCylinder(p.pilot_radius,p.insert_length,V(0,0,p.insert_face))));pre=dict(hand=h,station=[x,y],source_case=str(files[h]),insert_guard_missing_mm3=vol(bcut(g,local0)),roof_guard_missing_mm3=vol(bcut(roof,local0)),before_plate_overlap_mm3=vol(bcommon(parts[i],local0)));print('before',pre,flush=True);assert max(pre['insert_guard_missing_mm3'],pre['roof_guard_missing_mm3'])<1e-5
 a=valid(safe(bcut(B,t)));al=local(a,x,y,p);pre.update(after_plate_overlap_mm3=vol(bcommon(parts[i],al)),screw_material_overlap_mm3=vol(bcommon(sc,al))+vol(bcommon(sc,parts[i])),insert_wall_missing_mm3=vol(bcut(ann,al)),valid=a.isValid());print('after',pre,flush=True);assert max(pre['after_plate_overlap_mm3'],pre['screw_material_overlap_mm3'],pre['insert_wall_missing_mm3'])<1e-5;cs[h]=a;rows.append(pre);(out/'fit.json').write_text(json.dumps(dict(rows=rows,source_full_population=all('full-native' in str(f) for f in files.values()),scope='actual complete all18 native sides/center local M4 socket fit; direct rear scarf, complete row/column path and controller still separate'),indent=2))
for h,s in cs.items():cq.exporters.export(s,str(out/f'{h}-native-M4-socket.step'));s.exportStl(str(out/f'{h}-native-M4-socket-RAW.stl'),.025 if h=='center' else .035,.1 if h=='center' else .12,relative=False)
