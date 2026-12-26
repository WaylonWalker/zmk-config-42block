"""Native lower full cutter integration on rounded actual-seam upper cases.
Operands: our own source-generated native models only. Never original STEP.
V9a marker fixed exact diameter .05. No tolerance changes, raw serial CSG.
Clip native V9a within z<10.1 cap stage, retaining rail reaching z6.
"""
from pathlib import Path
import argparse,json,sys,math,time
import cadquery as cq
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'lower-v9a'))
from serial_ops import cut,intersect
from layout_exact import build as layout
def load(p):
 s=cq.importers.importStep(str(p)).solids().vals();assert len(s)==1 and s[0].isValid(),p;return s[0]
def variant_tool(regen=False):
 if regen:
  from assemble_negative_v9 import build
  s=build(marker_diameter=.05)
 else:s=load(R/'lower-v9a/generated-native-negative.step')
 # The upper geometry already exists, but keeping a redundant upper passage
 # in this lower operand preserves real connectivity of the tool and rail.
 t=intersect(s,cq.Solid.makeBox(60,60,30,cq.Vector(-30,-30,-20))) # z max10.0
 assert t.isValid() and len(t.Solids())==1
 return t
def marker(k,side):
 x=-k['x'] if side=='left' else k['x'];y=k['y'];angle=-k['rotation'] if side=='left' else k['rotation']
 # Cylinder is retained case material after negative subtraction.
 # Test at the marker centerline through shoulder, using exact z range.
 m=cq.Solid.makeCylinder(.025,.25,cq.Vector(-.635,3.81,2.35))
 return m.rotate((0,0,0),(0,0,1),angle).translate((x,y,0))
def placing(tool,k,side):
 x=-k['x'] if side=='left' else k['x'];y=k['y'];angle=-k['rotation'] if side=='left' else k['rotation']
 # Original layout flags for both hands false: full negative is not mirrored;
 # local pin/socket/rail handedness is identical and only yaw flips.
 return tool.rotate((0,0,0),(0,0,1),angle).translate((x,y,0))
def main(side,count,regen=False):
 out=R/'lower-v9a-proof';out.mkdir(exist_ok=True)
 body=load(R/'seam-rounded-proof'/f'{side}-rounded-upper.step')
 tool=variant_tool(regen);print('tool',tool.isValid(),len(tool.Solids()),tool.Volume(),flush=True)
 before=body
 rows=[]
 for i,k in enumerate(layout()[:count]):
  t=placing(tool,k,side)
  bv=body.Volume()
  try:
   f=cut(body,t)
   solids=f.Solids()
   row=dict(side=side,key=i+1,x=k['x'],y=k['y'],yaw=k['rotation'],valid=f.isValid(),solids=len(solids),removed_mm3=bv-f.Volume(),remaining_mm3=f.Volume())
   # Marker guard is exact original .05 cylinder; test core midsection,
   # report only native BRep retention. Not physical printable material.
   m=marker(k,side);marker_vol=intersect(f,m).Volume()
   row.update(marker_expected_mm3=m.Volume(),marker_retained_mm3=marker_vol)
   rows.append(row);print(row,flush=True)
  except Exception as e:
   rows.append(dict(side=side,key=i+1,error=str(e)));print(rows[-1],flush=True)
   break
  (out/f'{side}-{count}-progress.json').write_text(json.dumps(rows,indent=2))
  if not row['valid'] or row['solids']!=1 or row['removed_mm3']<=0:
   # Save only previous native valid state, not invalid geometry.
   print('STOP ON FIRST INVALID',side,i+1,flush=True);break
  body=f
  if i==0 or (i+1)%5==0 or i+1==count:
   # Checkpoint prior valid shape, avoid excessive tessellation per operation.
   cq.exporters.export(body,str(out/f'{side}-after-{i+1}-valid.step'))
   if i==0:
    body.exportStl(str(out/f'{side}-after-1-valid.stl'),.025,.1)
 n=sum(r.get('valid',False) and r.get('solids')==1 and r.get('removed_mm3',0)>0 for r in rows)
 (out/f'{side}-{count}-progress.json').write_text(json.dumps(rows,indent=2))
 # Guard cap region above 10.1: since cutter clipped at 10.0, geometry should stay identical.
 guard=cq.Solid.makeBox(400,250,20,cq.Vector(-200,-125,10.15))
 a=intersect(before,guard);b=intersect(body,guard)
 cap_added=cut(b,a).Volume(); cap_removed=cut(a,b).Volume()
 print('cap guard',cap_added,cap_removed,flush=True)
 assert cap_added<1e-4 and cap_removed<1e-4
 if n:
  step=out/f'{side}-lower-{n}.step';stl=out/f'{side}-lower-{n}.stl'
  cq.exporters.export(body,str(step));body.exportStl(str(stl),.025,.1)
  reload=load(step);assert reload.isValid()
  report=dict(side=side,requested=count,valid_completed=n,rows=rows,cap_guard_z_min=10.15,cap_added_mm3=cap_added,cap_removed_mm3=cap_removed,final_valid_reload=True,final_volume_mm3=body.Volume(),marker_note='0.05mm topological only; not expected physical material; guard tests local retained geometric cylinder, not slicer output',full_azimuth_policy='original left x mirror and yaw sign flip, cutter itself not mirrored')
  (out/f'{side}-lower-{n}-proof.json').write_text(json.dumps(report,indent=2)); print('done',side,n,flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('side',choices=['left','right']);a.add_argument('--count',type=int,default=21);a.add_argument('--regenerate-tool',action='store_true');x=a.parse_args();main(x.side,x.count,x.regenerate_tool)
