"""Actual CAD intersection audit. No geometry modified. Reference hardware proxies only."""
from pathlib import Path
import cadquery as cq,json,time
V=cq.Vector
R=Path(__file__).resolve().parent
S=R.parent
def load(p):
 s=cq.importers.importStep(str(p)).val();assert s.isValid(),str(p);return s
def bbox(s):
 b=s.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def volume(s):return sum(x.Volume() for x in s.Solids())
def common(a,b):
 if not a.isValid() or not b.isValid():raise ValueError('invalid input')
 q=a.intersect(b);return volume(q)
def main():
 out=R/'out'
 report={}
 # Genuine native local full-cutter coupon from V9a, not reference housing; same nominal z origins.
 coupon=load(S/'negative-refinement/v9-final-checkpoint/coupon-0.05.step')
 print('actual coupon bbox',bbox(coupon),flush=True)
 rows=[]
 for model,z in [('mx-switch',0),('durock-socket',1.8)]:
  for p in sorted(out.glob(model+'-*.step')):
   if '-material-' in p.name:continue
   s=load(p).translate((0,0,z));v=common(coupon,s)
   r=dict(model=model,part=p.stem,source_z=z,overlap_native_coupon_mm3=v)
   rows.append(r);print(r,flush=True)
 report['coupon_scope']='Native V9a cutter coupon only, old provisional nominal seating, no real component fit certification'
 report['coupon_bbox']=bbox(coupon);report['coupon_parts']=rows
 (out/'recovered-hardware-fit.json').write_text(json.dumps(report,indent=2))
 # Verify one actual standard seat and one saddle seat using actual rim-chamfer right case BRep.
 right=load(S/'porta-geometry/rim-chamfer-proof/right-rim-chamfer-v1.step')
 keys=json.loads((S/'configurator/full-native-42-studio/cap-layout.json').read_text())['placements']
 key2=next(p for p in keys if p['hand']=='right' and p['key']==2)
 thumb=next(p for p in keys if p['hand']=='right' and p['key']==19)
 actual=[]
 for k in [key2,thumb]:
  x,y,r=k['x'],k['y'],k['rotation']
  # Native crop solely for computational bounds; not used in generator or visual output.
  clip=cq.Solid.makeBox(26,26,26,V(-13,-13,-1)).rotate((0,0,0),(0,0,1),r).translate((x,y,0))
  local=right.intersect(clip)
  assert local.isValid(),('native crop',k)
  for model,z in [('mx-switch',0),('durock-socket',1.8)]:
   for p in sorted(out.glob(model+'-*.step')):
    if '-material-' in p.name:continue
    s=load(p).rotate((0,0,0),(0,0,1),r).translate((x,y,z));v=common(local,s)
    row=dict(key=k['key'],profile=k['profile'],model=model,part=p.stem,body_overlap_mm3=v)
    actual.append(row);print(row,flush=True)
  report['actual_right_case_parts']=actual
  (out/'recovered-hardware-fit.json').write_text(json.dumps(report,indent=2))
 if (out/'nrf.step').exists():
  h=load(S/'right-controller/positive-holder/out-v4-fit/nrf-holder-native-positioned.step')
  tool=load(S/'right-controller/out-v3/controller-positioned.step')
  rows=[]
  for typ in ['historical','holder-aligned']:
   for p in sorted(out.glob('nrf-'+typ+'-*.step')):
    q=load(p);ov=common(h,q);outside=volume(q.cut(tool));x=dict(pose=typ,material=p.stem,holder_overlap_mm3=ov,outside_actual_tool_mm3=outside)
    rows.append(x);print(x,flush=True)
  report['nrf_material_fit']=rows
  (out/'recovered-hardware-fit.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()
