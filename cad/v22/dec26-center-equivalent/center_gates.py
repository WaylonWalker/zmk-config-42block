"""Hardware/rail/seam scoped actual BRep checks on propagated center. No original material."""
from center_propagation import *
root=Path('../joint-m4/direct-seam-study').resolve();sys.path.insert(0,str(root))
from direct_scarf import Joint,cyl
from screen_direct import seam_point,trans

def check():
 old=load('../center-roof-orientation/out/center-transverse.step');new=load(O/'center-all-crossovers.step')
 report={'status':'actual CAD checks, no physical claim','original_volume_mm3':old.Volume(),'new_volume_mm3':new.Volume(),'gates':[]}
 def record(name,t):
  a=common(old,t);b=common(new,t);r=dict(name=name,old_material_mm3=a,new_material_mm3=b,removed_from_guard_mm3=a-b);report['gates'].append(r);print(r,flush=True);(O/'center-gates.json').write_text(json.dumps(report,indent=2));return r
 # Source native hardware cavity bounding guards with 1mm wall, no imported original.
 for name,src in [('battery','../center-battery/out-latch/battery-with-native-latch.step'),('reset','../center-battery/out-latch/reset-unblended.step'),('front-insert','../center-battery/out-latch/original-front-insert-benchmark.step'),('power','../center-power/out/power-tool-positioned.step')]:
  t=load(src);b=t.BoundingBox();g=cq.Solid.makeBox(b.xlen+2,b.ylen+2,b.zlen+2,V(b.xmin-1,b.ymin-1,b.zmin-1));record(name+' one-mm native cavity wall bbox',g)
 for name in ['power-holder-installed','power-grip-installed','power-switch-body-envelope']:
  t=load('../power-holder/out/'+name+'.step');record(name+' physical/illustrative overlap',t)
 # Exact actual rail guards are compounds (not single solid) sourced from placed layout.
 for side in ['right','left']:
  t=cq.importers.importStep(str(R/'wiring-native/out'/f'{side}-column-rail-guards.step')).val()
  for i,q in enumerate(t.Solids(),1):record(f'{side} column rail {i}',q)
 # Actual native side stock supersets bound all currently cut side bodies.
 for side in ['right','left']:
  record(side+' native uncut seam stock overlap',load(R/'seam-proof'/f'{side}-stock.step'))
 # Direct front and candidate rear M4 center bearing/insert guards: old vs new.
 for name,y,z,slope,access,shift in [('front',-42.5,12.5,.84,4.1,3.2),('rear-yaw0',72.5,16,math.tan(math.radians(25)),4.05,2.9)]:
  x,y,a=seam_point(y);p=Joint(slope=slope,z_cross=z,body_z=23,shaft_r=2.5,access_r=access,peak_x_shift=shift)
  g=trans(cyl(p,p.insert_face,p.insert_od/2+p.wall,p.insert_len),x,y,a)
  for sign in [1,-1]:record(f'{name} M4 insert guard {sign}',g if sign==1 else g.mirror('YZ'))
 report['status']='all scoped values recorded; zero rail intrusion and unchanged hardware guard expected; inspect values';(O/'center-gates.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':check()
