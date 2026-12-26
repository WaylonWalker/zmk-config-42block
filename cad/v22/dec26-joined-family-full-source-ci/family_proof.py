"""Native BRep family proof; no original geometry import. Representative cuts."""
from family import *
import argparse,sys,time
from pathlib import Path
import cadquery as cq
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut,BRepAlgoAPI_Common
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
def cut(a,*b):return a._bool_op((a,),b,BRepAlgoAPI_Cut(),parallel=False)
def common(a,*b):return a._bool_op((a,),b,BRepAlgoAPI_Common(),parallel=False)
def valid(s,n=1):
 return s.isValid() and len(s.Solids())==n and all(x.isValid() for x in s.Solids())
def bounds(s):
 b=Bnd_Box();BRepBndLib.AddOptimal_s(s.wrapped,b,False,False);return list(b.Get())
def row(s,label):
 return dict(stage=label,valid=s.isValid(),solids=len(s.Solids()),volume_mm3=s.Volume(),bbox_mm=bounds(s))
def placed(s,k,hand):
 x=k['x'] if hand=='right' else -k['x'];yaw=k['rotation'] if hand=='right' else -k['rotation']
 return s.rotate((0,0,0),(0,0,1),yaw).translate((x,k['y'],0))
def make_lower():
 import sys
 sys.path.insert(0,str(Path(__file__).parent/'lower_v9'))
 from assemble_negative_v9 import build
 s=build(marker_diameter=.05)
 t=common(s,cq.Solid.makeBox(60,60,30.1,cq.Vector(-30,-30,-20)))
 assert valid(t)
 return t
def export(s,path,mesh=True):
 cq.exporters.export(s,str(path)+'.step')
 if mesh:s.exportStl(str(path)+'.stl',.035,.12,relative=False)
def main(name,lower_only=False,out_root='proof'):
 out=Path(out_root)/name;out.mkdir(parents=True,exist_ok=True)
 spec=family_spec(name); data={'spec':spec,'stages':[],'representative_cuts':[],'blocker':None}
 def checkpoint(): (out/'proof.json').write_text(json.dumps(data,indent=2))
 try:
  stock,stages=build_stock(name)
  data['native_stock_features']=stages
  data['stages'].append(row(stock,'native source stock'));checkpoint();print(name,data['stages'][-1],flush=True)
  export(stock,out/'stock')
  seam=build_seam(name)
  assert valid(seam)
  part=cut(stock,seam,seam.mirror('YZ')).clean()
  assert valid(part,3),'variant seam must partition stock into 3 native solids'
  data['stages'].append(row(part,'variant native seam partition'));checkpoint();print(name,data['stages'][-1],flush=True)
  parts=sorted(part.Solids(),key=lambda s:s.Center().x)
  for label,p in zip(['left','center','right'],parts):
   cq.exporters.export(p,str(out/(label+'-stock.step')))
  well,wellreport=build_rounded_well(name)
  assert valid(well)
  data['rounded_well']=wellreport
  data['stages'].append(row(well,'source-native rounded cap well'));checkpoint()
  # Verify seam does not intersect the cap clearance footprint: report measured
  # intersection rather than assuming a valid split implies usable keys.
  seam_overlap=common(seam,well).Volume()
  mirror_seam_overlap=common(seam.mirror('YZ'),well.mirror('YZ')).Volume()
  data['well_seam_overlap_mm3']={'right':seam_overlap,'left':mirror_seam_overlap}
  # Test actual stock coverage of key-center cap tools only above cap floor.
  # Native stock has top chamfer and palm; partial cuts desirable at some
  # cap perimeter. Require actual positive removed volume for each center.
  upper=[];before=parts
  for label,p in zip(['left','right'],[parts[0],parts[2]]):
   cutter=well if label=='right' else well.mirror('YZ')
   a=cut(p,cutter)
   assert valid(a),f'{label} rounded well cut invalid'
   upper.append(a)
   v=p.Volume()-a.Volume();assert v>0
   data['stages'].append(dict(stage=f'{label} rounded cap well subtraction',removed_mm3=v,**{k:v for k,v in row(a,label).items() if k!='stage'}))
   cq.exporters.export(a,str(out/(label+'-well.step')))
   print(name,data['stages'][-1],flush=True)
  checkpoint()
  # Generate the current exact .05 native V9a tool from source. Actual
  # family case representative cuts include seam-side rear row, outboard
  # rear-row and outer thumb. No full-case readiness claim.
  t=make_lower()
  ks=build_layout(name);f=resolve(name)
  rear_count=f.columns
  representatives=[0,rear_count-1,len(ks)-1]
  labels=locations(name)[:len(ks)]
  for hand,a in zip(['left','right'],upper):
   for i in representatives:
    k=ks[i];bv=a.Volume();tool=placed(t,k,hand)
    overlap=common(tool,seam if hand=='right' else seam.mirror('YZ')).Volume()
    new=cut(a,tool)
    r={'hand':hand,'key_index':i+1,'key_id':labels[i]['source_id'],'profile':labels[i]['profile'],
       'valid':new.isValid(),'solids':len(new.Solids()),'removed_mm3':bv-new.Volume(),'seam_tool_overlap_mm3':overlap}
    data['representative_cuts'].append(r);print(name,r,flush=True);checkpoint()
    assert valid(new) and r['removed_mm3']>0,'representative cut failed; do not discard extra solids'
    a=new
   export(a,out/(hand+'-representative'))
  export(parts[1],out/'center-stock')
  # Claim native representative proof only once all requested real cuts pass.
  data['status']='REPRESENTATIVE_NATIVE_BREP_PASS'
 except Exception as e:
  data['status']='BLOCKED_NATIVE_PROOF'
  data['blocker']=str(e);print(name,'BLOCKER',str(e),flush=True)
 checkpoint()
 print('RESULT',name,data['status'],flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('name',choices=list(PRESETS));main(p.parse_args().name)
