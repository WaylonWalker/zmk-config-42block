"""Actual raw-clean native center against source seam stocks and M4 guard envelopes."""
from center_propagation import *
root=Path('../joint-m4/direct-seam-study').resolve();sys.path.insert(0,str(root))
from direct_scarf import Joint,cyl
from screen_direct import seam_point,trans
old=load('../center-roof-orientation/out/center-transverse.step');new=load(O/'center-native-equivalent-rim-review.step');rows=[]
def record(name,t):
 a=common(old,t);b=common(new,t);row=dict(name=name,old_material_mm3=a,new_material_mm3=b,removed_from_guard_mm3=a-b);rows.append(row);print(row,flush=True);(O/'final-seam-m4-gates.json').write_text(json.dumps(rows,indent=2))
for side in ['right','left']:
 # Superset of every source-subtracted side; exact zero overlap proves no seam assembly material collision.
 s=load(R/'seam-proof'/f'{side}-stock.step');v=common(new,s);rows.append(dict(name=side+' source native side stock overlap',overlap_mm3=v));print(rows[-1],flush=True);(O/'final-seam-m4-gates.json').write_text(json.dumps(rows,indent=2))
for name,y,z,slope,access,shift in [('front',-42.5,12.5,.84,4.1,3.2),('rear-yaw0',72.5,16,math.tan(math.radians(25)),4.05,2.9)]:
 x,y,ang=seam_point(y);p=Joint(slope=slope,z_cross=z,body_z=23,shaft_r=2.5,access_r=access,peak_x_shift=shift)
 g=trans(cyl(p,p.insert_face,p.insert_od/2+p.wall,p.insert_len),x,y,ang)
 for sign in [1,-1]:record(f'{name} center M4 insert material guard {sign}',g if sign==1 else g.mirror('YZ'))
