"""Approved deliberate NEW M4 pilot roof terminal flat Ø0.1mm.
Original source battery cavity transverse roof/latch and prior exact cone
benchmark retained. New M4 support roof follows same 45-degree source cone,
removing only mathematical final .05mm tip. This is native CAD feature,
not mesh cleanup or original MX cutter edit. Analytic cavity loss π*.05³/3.
"""
from native_cone_equivalent import *
from dataclasses import dataclass
@dataclass(frozen=True)
class RoofFinish:
    tip_radius:float=.05

def rear_flat(p,h,f=RoofFinish()):
 recess=h.boss_radius+h.boss_clearance;roof=h.boss_top+.3;end=h.insert_start+h.pilot_depth;top=end+h.pilot_radius-f.tip_radius
 profile=[(0,-4),(recess,-4),(recess,roof),(h.pilot_radius,roof+recess-h.pilot_radius),(h.pilot_radius,end),(f.tip_radius,top),(0,top)]
 return valid(cq.Workplane('XZ').polyline(profile).close().revolve(360,(0,0),(0,1)).val()).translate((0,p.screw_y,0))
def main():
 p=Battery();h=Hardware();f=RoofFinish();o=Path('out-flat');o.mkdir(exist_ok=True);base=load(R/'battery-without-original-insert-local.step');old=load(R/'battery-m4-new-tool-local.step');new=valid(fuse(base,rear_flat(p,h,f)));a,b=cut(old,new),cut(new,old)
 expected=math.pi*f.tip_radius**3/3;d=dict(tip_radius_mm=f.tip_radius,terminal_diameter_mm=2*f.tip_radius,tip_axial_reduction_mm=f.tip_radius,expected_analytic_cavity_loss_mm3=expected,old_minus_new_mm3=a.Volume(),new_minus_old_mm3=b.Volume(),valid=a.isValid() and b.isValid(),old_volume_mm3=old.Volume(),new_volume_mm3=new.Volume(),insert_start_mm=h.insert_start,insert_length_mm=h.insert_length,screw_tip_mm=h.seat_z+h.screw_length,roof_terminal_world_z_mm=h.insert_start+h.pilot_depth+h.pilot_radius-f.tip_radius+p.datum_z);assert d['valid'] and abs(a.Volume()-expected)<.0001 and b.Volume()<1e-6;print(d,flush=True);(o/'approved-roof-delta.json').write_text(json.dumps(d,indent=2))
 w=positioned(new,p);cq.exporters.export(new,str(o/'battery-m4-roof-flat-local.step'));cq.exporters.export(w,str(o/'battery-m4-roof-flat-world.step'));print('WORLD TOOL READY',flush=True)
 # Actual native compact center hardware plus guarded deliberate shared route.
 root=C/'proof-16.5/narrow36';center=load(root/'center-stock.step');route=load(C/'shared-route/shared-center-route.step');reset=load(P/'out-latch/reset-unblended.step');power=load('../center-power/out/power-tool-positioned.step');front=load(P/'out-latch/original-front-insert-benchmark.step');rows=[]
 for n,t in [('native_battery_M4_flat',w),('reset',reset),('power',power),('front_insert_original_benchmark',front),('shared_route',route)]:
  before=center.Volume();center=valid(cut(center,t));r=dict(stage=n,removed_mm3=before-center.Volume(),valid=True,solids=1);rows.append(r);print(r,flush=True)
 cq.exporters.export(center,str(o/'compact-center-flat-roof.step'));center.exportStl(str(o/'compact-center-flat-roof-RAW.stl'),.025,.1,relative=False);run=subprocess.run([sys.executable,'audit_raw_stl.py',str(o/'compact-center-flat-roof-RAW.stl')],capture_output=True,text=True);(o/'compact-center-flat-roof-strict.log').write_text(run.stdout+run.stderr);print(run.stdout,flush=True);(o/'compact-center-flat-roof-proof.json').write_text(json.dumps(dict(delta=d,rows=rows,raw_strict_pass=run.returncode==0,scope='actual compact center hardware/shared route; complete key crossovers and rear joint separate'),indent=2));assert run.returncode==0
if __name__=='__main__':main()
