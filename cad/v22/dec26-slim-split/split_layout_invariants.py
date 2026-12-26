"""Exact rigid per-hand normalization; no finger/thumb relative displacement."""
from family import *
from itertools import combinations
from pathlib import Path
from split_stock import envelope
r=[]
for n in SPLIT_PRESETS:
 a,b=build_layout(n),build_split_layout(n);d=[];yaw=[]
 for (i,j) in combinations(range(len(a)),2):
  u,v=a[i],a[j];w,x=b[i],b[j]
  d.append(abs(math.hypot(u['x']-v['x'],u['y']-v['y'])-math.hypot(w['x']-x['x'],w['y']-x['y'])))
  yaw.append(abs((u['rotation']-v['rotation'])-(w['rotation']-x['rotation'])))
 assert max(d)<1e-10 and max(yaw)<1e-10
 assert all(k['rotation']==0 for k in b[:-3]);assert [k['rotation'] for k in b[-3:]]==[-8,0,8]
 s=family_spec(n,electronics=Electronics(mode='split'));o=s['stock_parameters'];l=Layout();ll=locations(n,mode='split');assert all(u['y']==v['y'] and u['x']==-v['x'] and u['rotation']==-v['rotation'] for u,v in zip(ll[:len(a)],ll[len(a):]))
 lo_x,lo_y,hi_x,hi_y=envelope();pts=[(k['x']+rotate(x,y,k['rotation'])[0],k['y']+rotate(x,y,k['rotation'])[1]) for k in b for x in (lo_x,hi_x) for y in (lo_y,hi_y)]
 report=dict(name=n,keys_per_hand=len(a),pairwise_distances=len(d),max_pair_distance_error_mm=max(d),max_pair_yaw_error_deg=max(yaw),finger_yaw=0,thumb_yaw=[-8,0,8],normalized_hand_datum_mm=[70,0],inner_negative_margin_mm=min(x for x,y in pts)-s['split_contract']['right_inside_x_mm'],outer_negative_margin_mm=o['half_width']-max(x for x,y in pts),rear_negative_margin_mm=o['back_y']-max(y for x,y in pts),half_width_mm=s['split_contract']['half_width_mm'],stock_depth_mm=s['stock_depth_mm'])
 assert min(report['inner_negative_margin_mm'],report['outer_negative_margin_mm'],report['rear_negative_margin_mm'])>0
 r.append(report)
assert build_split_layout('wide36')==build_split_layout('narrow36') or max(math.hypot(a['x']-b['x'],a['y']-b['y']) for a,b in zip(build_split_layout('wide36'),build_split_layout('narrow36')))<1e-10
assert build_layout('original42')==exact42()
Path('split-layout-invariants.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
