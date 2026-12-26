"""Archive-backed logical 16-net map of current exact source key layout.
Historical mapping is firmware-derived logical only; MCU/socket physical roles
remain unverified. Preserve source provenance and compare all42 positions."""
import json,argparse,math
from pathlib import Path
from row_route_native import R,P,layout
a=argparse.ArgumentParser();a.add_argument('--reference-netlist-json',required=True,type=Path);a.add_argument('--out',required=True,type=Path);args=a.parse_args();args.out.mkdir(parents=True,exist_ok=True)
d=json.loads(args.reference_netlist_json.read_text());ks=layout();allrows=[]
for old in d['keys']:
 k=ks[old['key']-1];sign=-1 if old['hand']=='left' else 1;x=sign*k['x'];y=k['y'];yaw=sign*k['rotation'];err=math.hypot(x-old['x'],y-old['y']);assert err<1e-6 and yaw==old['rotation'] and old['mirror_x']==False
 allrows.append(dict(side=old['hand'],key=old['key'],firmware_position=old['position'],label=old['label'],row=old['row'],column=old['col'],row_gpio=old['row_gpio'],column_gpio=old['col_gpio'],source_pose_error_mm=err,current_pose=dict(x=x,y=y,z=0,yaw=yaw),thumb=old.get('thumb')))
assert len(allrows)==42 and len({(r['row'],r['column']) for r in allrows})==42
report=dict(source=d['source'],original_status=d['status'],diode_direction=d['diode_direction'],row_gpio=d['rows'],column_gpio=d['columns'],logical_nets=len(d['rows'])+len(d['columns']),current_key_count=len(allrows),largest_pose_difference_mm=max(r['source_pose_error_mm'] for r in allrows),physical_nets_verified=0,physical_terminal_assignments_verified=0,keys=allrows)
(args.out/'firmware-native-layout-logical-map.json').write_text(json.dumps(report,indent=2));print('logical source map',report['logical_nets'],'keys',report['current_key_count'],'max pose difference',report['largest_pose_difference_mm'])
