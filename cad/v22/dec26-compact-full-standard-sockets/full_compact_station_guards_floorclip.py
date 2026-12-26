"""Actual compact full case socket integration guards; source tools only.
Native source switch markers, complete V9a, direct seam hardware, shared and
regular native five-column route tools, center hardware and actual plate.
"""
from broad_m4 import *
from pathlib import Path
from dataclasses import replace
import sys,os,json,math
root=Path.cwd();joint=root.parent/'joint-m4/direct-seam-study';P=root.parent/'joined-compact36';sys.path.insert(0,str(P));from family import build_layout
from compact_screen import candidate,overlap
from family_proof import bounds as exact_bounds
from itertools import product
sys.path.insert(0,str(root.parent/'porta-geometry'));from lower_integration_v9 import marker,placing
sys.path.insert(0,str(joint));os.chdir(joint);from integrate_full_direct import front_setup,rear_setup
os.chdir(root);os.environ['M4_FRONT_RELIEF']='1'
from m4_shcs import positive as common_screw,M4 as ScrewSpec
from service_aperture import Service
p=M4();q=replace(Plate(),split_x=Plate().split_x+Service().plate_split_shift_mm);keys=build_layout(candidate(16.5));mx=cq.importers.importStep(str(root.parent/'porta-geometry/lower-v9a/generated-native-negative.step')).solids().val();assert valid(mx);plate=[load(f'out/plate-{i}-M4-service.step') for i in range(2)];shared=load(str(P/'shared-route/shared-center-route-guard.step'));routes=[]
for h in ['left','right']:
 for row in range(3):routes.append((h+'-row'+str(row),load(str(P/'compact-regular-rows'/f'{h}-row-{row}-guard.step'))))
for h in ['left','right']:
 sg=1 if h=='right' else -1;t=load(str(root.parent/'porta-geometry/wiring-native/out'/f'{h}-thumb-all-stacked-miter-tool.step')).translate((-sg*16.5,0,0));routes.append((h+'-thumb',t))
M=[]
for h in ['left','right']:
 sg=1 if h=='right' else -1
 for station,fn in [('front',front_setup),('rear',rear_setup)]:
  for feature,t in zip(['access','shaft','pilot','insert','bearing','screw','driver','heater'],fn(h)[3:11]):M.append((h+'-'+station+'-'+feature,t.translate((-sg*16.5,0,0))))
hw=[('battery',load(str(root.parent/'battery-cone-native-equivalent/out-flat/battery-m4-roof-flat-world.step'))),('power',load(str(root.parent/'center-power/out/power-tool-positioned.step'))),('reset',load(str(root.parent/'center-battery/out-latch/reset-unblended.step')))]
# Exact shared native full lower cut and marker tool disjoint from the new sockets.
rows=[];out=Path('full-fit');mxbb=exact_bounds(mx);out.mkdir(exist_ok=True)
for x,y in centers(q):
 h='center' if x==0 else 'right' if x>0 else 'left';t=socket(p).translate((x,y,0));g=guard(p).translate((x,y,0));pos_full=positive().translate((x,y,0));pos=bcommon(pos_full,cq.Solid.makeBox(400,300,20,V(-200,-150,0)));r=dict(station=[x,y],part=h,marker_hits=[],key_negative_hits=[],hardware_hits=[],route_hits=[],direct_M4_hits=[],below_floor_plate_root_guard_overlap=[])
 for hand in ['left','right']:
  for i,k in enumerate(keys):
   m=marker(k,hand);v=overlap(t,m)
   if v>1e-9:r['marker_hits'].append([hand,i+1,v])
   sg=1 if hand=='right' else -1;ang=math.radians(sg*k['rotation']);co,si=math.cos(ang),math.sin(ang);pts=[(sg*k['x']+co*u-si*v,k['y']+si*u+co*v) for u,v in product([mxbb[0],mxbb[3]],[mxbb[1],mxbb[4]])];mb=[min(q[0] for q in pts),min(q[1] for q in pts),mxbb[2],max(q[0] for q in pts),max(q[1] for q in pts),mxbb[5]];Tb=exact_bounds(t);Gb=exact_bounds(g);inter=lambda a,b:all(a[i]<=b[i+3]+1e-7 and b[i]<=a[i+3]+1e-7 for i in range(3));
   if inter(Tb,mb) or inter(Gb,mb):
    a=placing(mx,k,hand);v=overlap(t,a);w=overlap(g,a)
    if max(v,w)>1e-7:r['key_negative_hits'].append([hand,i+1,v,w])
 for n,a in hw:
  v=overlap(t,a);w=overlap(g,a)
  if max(v,w)>1e-7:r['hardware_hits'].append([n,v,w])
 for n,a in [('shared',shared)]+routes:
  v=overlap(t,a);w=overlap(g,a);b=overlap(pos,a);full=overlap(pos_full,a)
  if full-b>1e-7:r['below_floor_plate_root_guard_overlap'].append([n,full-b])
  if max(v,w,b)>1e-7:r['route_hits'].append([n,v,w,b])
 for n,a in M:
  v=overlap(t,a);w=overlap(g,a);b=overlap(pos,a)
  if max(v,w,b)>1e-7:r['direct_M4_hits'].append([n,v,w,b])
 print(r,flush=True);rows.append(r);(out/'full-station-guard-proof-floorclip.json').write_text(json.dumps(dict(rows=rows,all_pass=all(not q[k] for q in rows for k in ['marker_hits','key_negative_hits','hardware_hits','route_hits','direct_M4_hits']),scope='all native source station guard tools; actual protruding positive boss clipped z>=0, report nonintrusive below-floor plate base disk overlap separately because source route guard deliberately extends below floor;  conservative exact native full MX bounding rectangle transformed by actual signed yaw prefilters strictly disjoint tools; exact native Boolean otherwise; direct rear scarf and full row/column case integration separate'),indent=2));assert all(not r[k] for k in ['marker_hits','key_negative_hits','hardware_hits','route_hits','direct_M4_hits'])
