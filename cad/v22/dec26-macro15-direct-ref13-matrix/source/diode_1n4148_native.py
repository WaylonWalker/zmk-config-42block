"""Independent native 1N4148 DO-35 model and actual-case local fit probe.

Owner confirmed diode type. Package reference Vishay 81857; actual bag maker
and caliper dimensions unknown, so nominal and upper-size envelopes are
separate source parameters. The installed source photo confirms axial body
alongside socket fork and cathode lead toward row. No owner photo is shipped.
"""
from pathlib import Path
from dataclasses import dataclass,asdict
import argparse,json,math,cadquery as cq
from matrix_native_witness import V,sweep,native_path,tube,overlap,valid,ROWS,COLS
REFERENCE='https://www.vishay.com/docs/81857/1n4148.pdf#page=3'
@dataclass(frozen=True)
class Diode:
 label:str='nominal-DO35-reference'
 body_diameter_mm:float=1.65
 body_length_mm:float=3.4
 center_z_mm:float=.90
 body_start_y_mm:float=6.35
 body_x_mm:float=6.90
 radial_clearance_mm:float=.05
 lead_diameter_mm:float=.55
 lead_guard_diameter_mm:float=.65
def parts(p=Diode(),row_y=14):
 st=(p.body_x_mm,p.body_start_y_mm,p.center_z_mm);end=(p.body_x_mm,p.body_start_y_mm+p.body_length_mm,p.center_z_mm)
 radius=p.body_diameter_mm/2;glass=valid(cq.Solid.makeCylinder(radius,p.body_length_mm,V(*st),V(0,1,0)))
 bodyguard=valid(cq.Solid.makeCylinder(radius+p.radial_clearance_mm,p.body_length_mm+.10,V(st[0],st[1]-.05,st[2]),V(0,1,0)))
 stripe=valid(cq.Solid.makeCylinder(radius+.01,.45,V(end[0],end[1]-.65,end[2]),V(0,1,0))) # cathode marking toward row
 anodepts=[(6.59,5.08,.725),st];anode=tube(*anodepts,p.lead_diameter_mm/2);anodeguard=tube(*anodepts,p.lead_guard_diameter_mm/2)
 # Keep the first trimmed lead section straight beside the glass before
 # beginning the bend. Actual installation/lead handling remains physical.
 cp=[end,(end[0],end[1]+.65,end[2]),(end[0],row_y-.75,.45),(end[0],row_y+.15,.45)]
 w,rad=native_path(cp,.60);cathode=sweep(w,p.lead_diameter_mm/2);cathodeguard=sweep(w,p.lead_guard_diameter_mm/2)
 return {'glass':glass,'stripe':stripe,'bodyguard':bodyguard,'anode':anode,'anodeguard':anodeguard,'cathode':cathode,'cathodeguard':cathodeguard},dict(anode_terminal_proxy=anodepts[0],glass_start=st,glass_end=end,cathode_to_row=cp[-1],anode_trimmed_centerline_mm=(V(*anodepts[1])-V(*anodepts[0])).Length,cathode_trimmed_centerline_mm=w.Length(),cathode_bend_radii_mm=rad)
def main():
 a=argparse.ArgumentParser();a.add_argument('--case',type=Path,required=True);a.add_argument('--cover',type=Path,required=True);a.add_argument('--output',type=Path,required=True);a.add_argument('--local-only',action='store_true');x=a.parse_args();d=x.output;d.mkdir(parents=True,exist_ok=True);b=valid(cq.importers.importStep(str(x.case)).val());c=valid(cq.importers.importStep(str(x.cover)).val())
 # Actual central column / middle row material crop, strict contains every
 # local candidate. Full fifteen verification follows if nominal fits.
 y=11.;xx=0.;box=cq.Solid.makeBox(18,14,3.2,V(-8,14,-.1));bc=b.intersect(box);cc=c.intersect(box);assert bc.isValid()
 configs=[Diode(),Diode(label='max-Vishay-body',body_diameter_mm=1.75,body_start_y_mm=6.35,center_z_mm=.925),Diode(label='unknown-maker-3.9-upper-length',body_diameter_mm=1.75,body_length_mm=3.9,body_start_y_mm=5.85,center_z_mm=.925)]
 rows=[]
 for p in configs:
  shapes,leads=parts(p,14);world={n:s.translate((xx,y,0)) for n,s in shapes.items()}
  for n,s in world.items():
   bb=s.BoundingBox();z=box.BoundingBox();assert bb.xmin>=z.xmin and bb.xmax<=z.xmax and bb.ymin>=z.ymin and bb.ymax<=z.ymax and bb.zmin>=z.zmin and bb.zmax<=z.zmax,n
  vals={n:{'actual_case_mm3':overlap(s,bc),'actual_cover_mm3':overlap(s,cc)}for n,s in world.items()}
  r=dict(parameters=asdict(p),source_reference=REFERENCE,leads=leads,actual_middle_key_clearance=vals);rows.append(r);print('diode local',r,flush=True);(d/'diode-local-probe.json').write_text(json.dumps(rows,indent=2)+'\n')
  for n,s in world.items():cq.exporters.export(s,str(d/f'{p.label}-{n}.step'))
 if x.local_only:return
 # Nominal only. Body and actual trimmed lead witness remain separate, not
 # an electrically shorted row. Full exact original source material check.
 p=configs[0];world={n:[]for n in parts(p)[0]}
 for yy in ROWS:
  for xx in COLS:
   ss,ll=parts(p,12 if yy==30 else 14)
   for n,s in ss.items():world[n].append(s.translate((xx,yy,0)))
 groups={n:cq.Compound.makeCompound(s)for n,s in world.items()}
 rep=dict(scope='Owner part type confirmed; source-reference nominal body geometry and inferred installed terminal/lead pose, no physical fit certificate',package=asdict(p),source_reference=REFERENCE,actual_fifteen={})
 for n,s in groups.items():
  cq.exporters.export(s,str(d/f'all-15-{n}.step'));s.exportStl(str(d/f'all-15-{n}.stl'),.025,.1,relative=False)
  rep['actual_fifteen'][n]={'case_overlap_mm3':overlap(s,b),'cover_overlap_mm3':overlap(s,c)}
  print(n,rep['actual_fifteen'][n],flush=True);(d/'diode-all15-probe.json').write_text(json.dumps(rep,indent=2)+'\n')
if __name__=='__main__':main()
