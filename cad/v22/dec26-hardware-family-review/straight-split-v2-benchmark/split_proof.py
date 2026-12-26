"""Standalone split proof: actual native closed inner walls and representative cuts."""
from family import *
from split_stock import build_right,Split,envelope
from family_proof import cut,common,valid,bounds,row,placed,make_lower,export
from pathlib import Path
import argparse
def main(n,out_root="split-proof"):
 out=Path(out_root)/n;out.mkdir(parents=True,exist_ok=True)
 d={'spec':family_spec(n,electronics=Electronics(mode='split')),'stages':[],'cuts':[],'blocker':None}
 def ck(): (out/'proof.json').write_text(json.dumps(d,indent=2))
 try:
  keys=build_split_layout(n);o=split_stock_parameters(n);right,r=build_right(keys,o)
  assert valid(right)
  left=right.mirror('YZ')
  assert valid(left)
  x=r['inside_x_mm'];sp=Split()
  d['native_split_features']=r
  d['stages'].append(row(right,'new standalone right stock'))
  d['stages'].append(row(left,'new standalone left stock (native geometric mirror)'))
  ck();print(n,'stock',r,flush=True)
  export(right,out/'right-stock')
  export(left,out/'left-stock')
  # Explicit guard across full height and the entire new closed inside wall,
  # before and after actual rounded cap well + representative full cutter.
  # Keep half margin (=4 mm) as untouched stock; native chamfer carved prior.
  guard_width=sp.inside_wall_margin/2
  well,wellreport=build_split_rounded_well(n);assert valid(well)
  d['well_report']=wellreport
  t=make_lower()
  f=resolve(n);reps=[0,f.columns-1,len(keys)-1]
  labels=locations(n,mode='split')[:len(keys)]
  for hand,p in [('right',right),('left',left)]:
   gx=x if hand=='right' else -x-guard_width
   guard=cq.Solid.makeBox(guard_width,o.back_y-o.front_y+o.wrist_depth+40,o.height+2,cq.Vector(gx,o.front_y-o.wrist_depth-20,-1))
   guard0=common(p,guard)
   # Positive nonzero native material in newly generated inner wall.
   assert guard0.Volume()>0
   w=well if hand=='right' else well.mirror('YZ')
   b=cut(p,w)
   assert valid(b),f'{hand} independent cap well invalid'
   d['stages'].append(row(b,hand+' native rounded well'))
   for i in reps:
    k=keys[i];before=b.Volume()
    b=cut(b,placed(t,k,hand))
    assert valid(b),f'{hand} independent representative cut {i} invalid'
    r0=dict(hand=hand,key_index=i+1,key_id=labels[i]['source_id'],removed_mm3=before-b.Volume(),valid=b.isValid(),solids=len(b.Solids()))
    assert r0['removed_mm3']>0;d['cuts'].append(r0);print(n,r0,flush=True);ck()
   g1=common(b,guard)
   removed=cut(guard0,g1).Volume();added=cut(g1,guard0).Volume()
   d.setdefault('inner_guard',{})[hand]={'nominal_half_margin_mm':guard_width,'before_mm3':guard0.Volume(),'after_mm3':g1.Volume(),'removed_mm3':removed,'added_mm3':added}
   assert abs(removed)<1e-5 and abs(added)<1e-5,'new standalone inside wall has been breached'
   export(b,out/(hand+'-representative'))
  d['status']='STANDALONE_CLOSED_WALL_REPRESENTATIVE_NATIVE_BREP_PASS'
 except Exception as e:
  d['status']='BLOCKED_NATIVE_SPLIT_PROOF';d['blocker']=str(e);print(n,'BLOCKER',str(e),flush=True)
 ck();print(n,'RESULT',d['status'],flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('preset',choices=list(PRESETS));a.add_argument('--out-root',default='split-proof');p=a.parse_args();main(p.preset,p.out_root)
