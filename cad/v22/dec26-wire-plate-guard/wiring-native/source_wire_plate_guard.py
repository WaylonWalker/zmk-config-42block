"""Exact native provisional source wire/rail guard vs actual native service plate.
Uses generated CAD plate STEP only; no original reference geometry. Guard
placement is source geometric candidate, not physical/certified wire assembly.
"""
import argparse,json
from pathlib import Path
from dataclasses import replace
import cadquery as cq
from row_route_native import R,P,Trace,Layout,pts,row_tools,world,sweep,fuse,load,fastover,intersect,V
from left_row_route_native import LeftTrace,pts as lpts,row_tools as ltools,world as lworld
from thumb_row_native import ThumbTrace,tools as th_rows
from thumb_column_native import ThumbColumn,tool as th_col
from thumb_wire_height_guards import WirePacking
from center_return_native import CenterReturn,tool as center_reg
from center_thumb_return_native import ThumbReturn,tool as center_thumb
from right_regular_miter_all import Ends

def main():
 a=argparse.ArgumentParser();a.add_argument('--plate',type=Path,action='append',required=True);a.add_argument('--left-native-rail-guards',type=Path,required=True);a.add_argument('--right-native-rail-guards',type=Path,required=True);a.add_argument('--out',type=Path,required=True);args=a.parse_args();out=args.out;out.mkdir(parents=True,exist_ok=True);plates=[load(p) for p in args.plate];positive=[];clip=cq.Solid.makeBox(400,250,30,V(-200,-125,0));
 for i,t in enumerate(plates):
  q=intersect(t,clip);pieces=q.Solids();assert all(x.isValid() for x in pieces);positive.append(pieces);print("plate positive volume",i,len(pieces),sum(x.Volume() for x in pieces),flush=True)
 p=WirePacking();gs=[]
 for side in ['right','left']:
  tr,b=th_rows(ThumbTrace(diameter=p.diameter,z=p.row_center_z),side=side);g=fuse(tr,*[x for _,x in b]);gs.append((f'{side}-thumb-row-height-guard',g))
  for c in range(3):gs.append((f'{side}-thumb-column-{c}-height-guard',th_col(c,side,ThumbColumn(diameter=p.diameter,z=p.column_center_z))))
  rails=cq.importers.importStep(str(args.left_native_rail_guards if side=='left' else args.right_native_rail_guards)).solids().vals();assert len(rails)==6
  for i,x in enumerate(rails):gs.append((f'{side}-regular-column-{i+1}-proven-rail-guard',x))
  for row in [2,1,0]:
   if side=='right':
    q=replace(Trace(),diameter=p.diameter,trunk_z=p.row_center_z,branch_z=p.row_center_z,transition_mode='right');path=pts(q,row=row);x,y,z=path[-1];path[-1]=(x+{0:0,1:Ends().middle_outer_reach_extra,2:Ends().top_outer_reach_extra}[row],y,z);t=world(sweep(path,p.diameter/2,'right'));_,bs=row_tools(row,q)
   else:
    q=replace(LeftTrace(),diameter=p.diameter,trunk_z=p.row_center_z,branch_z=p.row_center_z,transition_mode='right');path=lpts(q,row=row);_,y,z=path[0];path[0]=(-59.2,y,z);_,y,z=path[-1];path[-1]=(-160,y,z);t=lworld(sweep(path,p.diameter/2,'right'));_,bs=ltools(row,q)
   gs.append((f'{side}-regular-row-{row}-height-trunk-guard',t))
   for k,_,b in bs:gs.append((f'{side}-regular-row-{row}-branch-{k}-height-guard',b))
 for row in [0,1,2]:gs.append((f'center-regular-row-{row}-height-guard',center_reg(row,CenterReturn(diameter=p.diameter,z=p.row_center_z))))
 gs.append(('center-thumb-row-height-guard',center_thumb(ThumbReturn(diameter=p.diameter,z=p.row_center_z))))
 records=[]
 for name,g in gs:
  assert g.isValid();r=dict(guard=name,guard_volume_mm3=g.Volume(),plate_overlap_mm3=[dict(plate=i,volume_mm3=(sum(fastover(g,b) for b in ps) if g.BoundingBox().zmin>=-1e-6 else fastover(g,plates[i]))) for i,ps in enumerate(positive)]);records.append(r)
  if any(x['volume_mm3']>1e-9 for x in r['plate_overlap_mm3']):print('COLLISION',r,flush=True)
 (out/'actual-service-plate-source-wire-guard-audit.json').write_text(json.dumps(dict(status='exact static proposed source wire and previously proved rail guard volume overlap against actual native assembled plate BRePs; exact positive plate z>=0 components only for guards nominally above floor, full body otherwise; no terminal/bend/install/electrical proof',plates=[p.name for p in args.plate],guards=records,guard_count=len(records),colliding_guards=sum(any(x['volume_mm3']>1e-9 for x in r['plate_overlap_mm3']) for r in records)),indent=2));print('complete',len(records),'colliding',sum(any(x['volume_mm3']>1e-9 for x in r['plate_overlap_mm3']) for r in records),flush=True)
if __name__=='__main__':main()
