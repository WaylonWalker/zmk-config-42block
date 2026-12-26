"""Independent source layout checks for requested joined variants.
Does not change native geometry; the split source module is audited separately.
"""
import json,math
from pathlib import Path
from family import Layout,PRESETS,build_layout,locations,stock_parameters
p=Layout();base={k['hand']+'-'+k['source_id']:k for k in locations('original42')};rows=[]
for name in PRESETS:
 f=PRESETS[name];ks=locations(name);o=stock_parameters(name);common=[k for k in ks if k['hand']+'-'+k['source_id'] in base];shift=f.outward_offset_mm;err=max(math.hypot(k['x']-base[k['hand']+'-'+k['source_id']]['x']-(shift if k['hand']=='right' else -shift),k['y']-base[k['hand']+'-'+k['source_id']]['y']) for k in common);rot=max(abs(k['rotation']-base[k['hand']+'-'+k['source_id']]['rotation']) for k in common)
 thumb=[k for k in ks if k['profile']=='saddle'];td=max(abs(math.hypot(a['x']-b['x'],a['y']-b['y'])-math.hypot(base[a['hand']+'-'+a['source_id']]['x']-base[b['hand']+'-'+b['source_id']]['x'],base[a['hand']+'-'+a['source_id']]['y']-base[b['hand']+'-'+b['source_id']]['y'])) for a in thumb for b in ks if a['hand']==b['hand'] and b['hand']+'-'+b['source_id'] in base)
 assert err<1e-8 and rot<1e-8 and td<1e-8
 rows.append(dict(preset=name,keys=len(ks),width_mm=2*o.half_width,depth_mm=o.back_y-o.front_y+o.wrist_depth,per_hand_outward_mm=shift,source_retained_key_count=len(common),max_retained_pose_delta_after_rigid_translation_mm=err,max_retained_yaw_error_deg=rot,max_thumb_relative_distance_delta_mm=td))
print(json.dumps(rows,indent=2))
