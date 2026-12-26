"""Static exact source inventory; no source CAD imports or mutations."""
import ast,hashlib,json,sys
from pathlib import Path
p=Path(sys.argv[1]);wide=Path(sys.argv[2]);O=Path('out');O.mkdir(exist_ok=True)
names={'plate_m4_recess.py','door_m4.py','door_m4_pointed_legacy.py','broad_m4.py','plate_boss.py','m4_shcs.py','macro15.py','native_internal_m4_mounts.py','compact_wireless_m4.py','compact_wireless_service_plate.py','compact_usb_housing.py','native_tapered_macro9.py','socket_sled_native_v3_core.py','flush_door_standard_recess.py','wide36_two_mm_plate.py','m4_plate_minimum_coupon.py','native_m4_roof_flat.py','pilot_roof_native.py','latest_cold.py','narrow_complete.py','narrow_merged.py','macro15_original_recess_successor.py','bridge_seam.py','proof_coupon.py','full_sled_mount_case.py','full_sled_mount_case_serial.py','sled_native_fit_v2.py'}
keys=('head','seat','shaft','pilot','insert','screw','boss','mount','plate','cover','pass_','driver','radial_wall','guard_wall','under','roof_tip')
rows=[]
for base,label in [(p,'repository-v22'),(wide,'wide36-current-plate-source')]:
 for f in sorted(base.rglob('*.py')):
  if f.name not in names or '__pycache__'in f.parts:continue
  s=f.read_text();d={}
  try:t=ast.parse(s)
  except SyntaxError:continue
  for n in ast.walk(t):
   if isinstance(n,ast.ClassDef):
    vals={}
    for a in n.body:
     if isinstance(a,ast.AnnAssign)and isinstance(a.target,ast.Name):
      if any(q in a.target.id for q in keys):
       try:vals[a.target.id]=ast.literal_eval(a.value)
       except Exception:vals[a.target.id]=ast.unparse(a.value)
    if vals:d[n.name]=vals
  calls=[]
  for i,line in enumerate(s.splitlines(),1):
   if 'PlateRecess(' in line or ('pilot' in line and ('profile='in line or 'pilot_depth='in line)) or ('insert_start_z' in line and 'seat_z' in line):
    calls.append(dict(line=i,text=line.strip()[:500]))
  rows.append(dict(source_group=label,path=str(f.relative_to(base)),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),fields=d,callsite_lines=calls))
groups={}
for r in rows:groups.setdefault(r['sha256'],[]).append(r['source_group']+'/'+r['path'])
(O/'source-inventory.json').write_text(json.dumps(dict(scope='static source variant inventory and callsite numeric fields, not actual native fit certification',files=rows,byte_identical_groups=groups),indent=2))
print('files',len(rows),'unique hashes',len(groups))
for n in ['plate_m4_recess.py','door_m4.py','door_m4_pointed_legacy.py','broad_m4.py','m4_shcs.py']:
 rr=[x for x in rows if Path(x['path']).name==n];print(n,len(rr),'unique',len({x['sha256']for x in rr}))
