"""Actual native compact joined36 hardware/negative/seam screening.
Only source-generated/native STEP inputs; no original reference geometry operand.
"""
from family import *
from family_proof import cut,common,valid,bounds,placed
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse
from pathlib import Path
import sys, time
ROOT=Path('..')
def load(p):
 s=cq.importers.importStep(str(ROOT/p)).solids().val();assert valid(s);return s
def bb_inter(a,b):
 x,y=a.BoundingBox(),b.BoundingBox();return not(x.xmax<y.xmin or x.xmin>y.xmax or x.ymax<y.ymin or x.ymin>y.ymax or x.zmax<y.zmin or x.zmin>y.zmax)
def overlap(a,b):return common(a,b).Volume() if bb_inter(a,b) else 0.
def req(name,s,base):
 q=common(s,base);assert q.isValid()
 return name,s,q
# Source transverse native battery tool is source-local. Position exact source transform.
def hardware():
 base=load('porta-geometry/seam-proof/center-stock.step');old=load('center-roof-orientation/out/battery-transverse.step');battery=old.rotate((0,0,0),(0,0,1),-90).translate((0,25,1))
 reset=load('center-battery/out-latch/reset-unblended.step');power=load('center-power/out/power-tool-positioned.step');insert=load('center-battery/out-latch/original-front-insert-benchmark.step')
 door=load('center-battery/door-variant-v2/battery-new-m4-tool.step').rotate((0,0,0),(0,0,1),-90).translate((0,25,1))
 positive=load('center-battery/envelope-review/battery-envelope-positioned.step')
 out=[req('source_transverse_battery',battery,base),req('native_reset',reset,base),req('native_power',power,base),req('native_front_insert',insert,base),req('new_M4_battery_tool',door,base)]
 for n,s,q in out:print('hardware',n,bounds(s),q.Volume(),flush=True)
 print('positive battery',bounds(positive),flush=True)
 return base,out,positive

def candidate(d):return replace(PRESETS['narrow36'],outward_offset_mm=-d)
def native_parts(f):
 stock,_=build_stock(f);seam=build_seam(f);q=cut(stock,seam,seam.mirror('YZ')).clean();assert valid(q,3)
 return stock,sorted(q.Solids(),key=lambda s:s.Center().x),seam

def screen(d,hw,tool,nrf,positive_battery):
 f=candidate(d);stock,parts,seam=native_parts(f);left,center,right=parts;o=stock_parameters(f);keys=build_layout(f);loc=locations(f)
 report={'inward_shift_per_hand_mm':d,'shoulder_gap_mm':Layout().shoulder_gap-2*d,'stock_width_mm':2*o.half_width,'stock_depth_mm':o.back_y-(o.front_y-o.wrist_depth),'native_three_partition_valid':True,'hardware_center_coverage':[],'key_hardware_overlap':[]}
 for n,s,q in hw:
  full=q.Volume();inside=overlap(q,center);miss=full-inside
  # conservative lateral 1mm wall test: actual original hardware void shifted +/−1 in X and clipped to original hardware stock by q.
  guard_miss=max(full-overlap(q.translate((dx,0,0)),center) for dx in (-1,1))
  row=dict(name=n,baseline_hardware_void_mm3=full,missing_from_center_mm3=max(0.,miss),worst_X1mm_guard_missing_mm3=max(0.,guard_miss));report['hardware_center_coverage'].append(row);print(d,row,flush=True)
 # Physical positive battery plus all hardware negative envelopes; full native switch cutter intersections (actual bool when bounds overlap).
 for hand in ('right','left'):
  for i,k in enumerate(keys):
   t=placed(tool,k,hand)
   for n,s,_ in hw:
    if n=='new_M4_battery_tool':continue # alternate, already screen separate below
    v=overlap(t,s)
    if v>1e-6:report['key_hardware_overlap'].append(dict(hand=hand,key=i+1,component=n,intersection_mm3=v))
   for n,s in [('new_M4_battery_tool',hw[-1][1]),('battery_positive_envelope',positive_battery)]:
    v=overlap(t,s)
    if v>1e-6:report['key_hardware_overlap'].append(dict(hand=hand,key=i+1,component=n,intersection_mm3=v))
 # Cap-to-cap overlap between hands is evaluated via entire native rounded well + exact rim/nominal cap clear volumes.
 well,_=build_rounded_well(f);wother=well.mirror('YZ');report['cap_well_opposite_hand_overlap_mm3']=overlap(well,wother)
 # Front-palm alternate nRF with original wrist-relative mounting datum, no physical board fit assumption.
 pocket=nrf.rotate((0,0,0),(0,0,1),-90).translate((o.wrist_center_x,o.front_y-o.wrist_depth,0));in_stock=common(pocket,right).Volume();expected=common(pocket,stock).Volume();report['front_nrf_pocket']={'position':[o.wrist_center_x,o.front_y-o.wrist_depth,0],'right_part_coverage_mm3':in_stock,'whole_stock_coverage_mm3':expected,'left_right_key_overlap_mm3':sum(overlap(pocket,placed(tool,k,'right')) for k in keys),'center_hardware_overlap_mm3':sum(overlap(pocket,s) for n,s,_ in hw)}
 # Existing native seam station positions translate exactly with source path; source tool geometry not recreated here.
 report['M4_station_translation_mm']=-d
 out=Path('screen')/f'{d:g}';out.mkdir(parents=True,exist_ok=True)
 for name,p in zip(('left','center','right'),parts): cq.exporters.export(p,str(out/(name+'-stock.step')))
 cq.exporters.export(stock,str(out/'stock.step'));(out/'screen.json').write_text(json.dumps(report,indent=2));print('RESULT',d,report,flush=True)
 return report
if __name__=='__main__':
 base,hw,positive=hardware();tool=common(load('porta-geometry/lower-v9a/generated-native-negative.step'),cq.Solid.makeBox(60,60,30.1,V(-30,-30,-20)));assert valid(tool)
 nrf=load('right-controller/holder-v3-True.step')
 for d in [float(x) for x in sys.argv[1:]]:screen(d,hw,tool,nrf,positive)
