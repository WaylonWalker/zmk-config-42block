"""Actual full native wide36 raw-gated case parts receive five source-compatible
2mm broad-plate M4 socket tools, preserving baseline. No seam/trace/door claim.
Requires same-run source completed case proof and independent preflight guards.
"""
import argparse,json,hashlib,sys
from pathlib import Path
import cadquery as cq
from broad_m4 import M4,vol,bcut,bcommon,socket,guard,screw,insert
from plate_boss import Plate,centers,valid,V
from m4_shcs import M4 as Actual,positive,pose

def load(p):return valid(cq.importers.importStep(str(p)).solids().val())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def ov(a,b):
 A,B=a.BoundingBox(),b.BoundingBox()
 if any(getattr(A,k+'max')<getattr(B,k+'min')-1e-7 or getattr(B,k+'max')<getattr(A,k+'min')-1e-7 for k in ['x','y','z']):return 0.
 return vol(bcommon(a,b))
def main():
 a=argparse.ArgumentParser();a.add_argument('--case-proof',type=Path,required=True);a.add_argument('--plate-proof',type=Path,required=True);a.add_argument('--family-source',type=Path,required=True);a.add_argument('--part',choices=['left','right','center'],required=True);a.add_argument('--out',type=Path,required=True);k=a.parse_args();h=k.part;o=k.out;o.mkdir(parents=True,exist_ok=False);sys.path.insert(0,str(k.family_source.resolve()));from family import build_layout;from family_proof import placed
 r=json.loads((k.case_proof/h/'proof.json').read_text());src=k.case_proof/h/(h+'.step');assert r['source_only'] and r['variant']=='wide36' and r['status']=='native engineering proof exact raw topology pass' and sha(src)==r['step_sha256'];assert sha(k.case_proof/h/(h+'.stl'))==r['mesh_sha256']
 pf=json.loads((k.plate_proof/'actual-stock-key-preflight.json').read_text());assert len(pf['rows'])==5 and all(not x['key_conflicts'] and max(x['insert_full_guard_outside_stock_mm3'],x['roof_guard_outside_stock_mm3'],x['actual_common_shcs_to_plate_mm3'])<1e-8 for x in pf['rows'])
 keys=build_layout('wide36');p=M4();q=Plate(thickness=2.,split_x=-38.005);body=load(src);plates=[load(k.plate_proof/f'plate-{i}-world.step') for i in range(2)];actual=positive(Actual(),detailed=False);rows=[]
 marker=[placed(cq.Solid.makeCylinder(.025,.25,V(-.635,3.81,2.35)),c,side)for side in ['left','right'] for c in keys];M=cq.Compound.makeCompound(marker);before_marker=vol(bcommon(body,M))
 for x,y in centers(q):
  owner='center' if x==0 else 'right' if x>0 else 'left'
  if owner!=h:continue
  i=0 if x<q.split_x else 1;T=lambda z:z.translate((x,y,0));roi=cq.Solid.makeBox(18,18,27,V(x-9,y-9,-1));b=bcommon(body,roi);t=T(socket(p));g=T(guard(p));roof=cq.Solid.makeCylinder(p.pilot_radius,.15,V(x,y,p.roof_top-.15));roof_cap=cq.Solid.makeCylinder(p.pilot_radius,.15,V(x,y,p.roof_top));roof_material=bcut(roof,t);intentional_roof_void=ov(roof,t);sc=pose(actual,(x,y,p.screw_seat),(0,0,1));pr=T(cq.Solid.makeCylinder(p.pilot_radius,p.insert_length,V(0,0,p.insert_face)));ann=bcut(g,pr)
  pre=dict(station=[x,y],insert_guard_missing_mm3=vol(bcut(g,b)),roof_guard_missing_mm3=vol(bcut(roof,b)),native_derived_socket_positive_removal_mm3=ov(t,b),positive_plate_before_mm3=ov(plates[i],b));assert max(pre['insert_guard_missing_mm3'],pre['roof_guard_missing_mm3'])<1e-7 and pre['native_derived_socket_positive_removal_mm3']>0,pre
  z=bcut(body,t);assert z.isValid() and len(z.Solids())==1;al=bcommon(z,roi);post=dict(actual_removed_mm3=body.Volume()-z.Volume(),after_plate_overlap_mm3=ov(plates[i],al),actual_screw_overlap_mm3=ov(sc,al)+ov(sc,plates[i]),wall_guard_missing_mm3=vol(bcut(ann,al)),roof_guard_missing_mm3=vol(bcut(roof_material,al)),roof_cap_guard_missing_mm3=vol(bcut(roof_cap,al)),intended_apex_roof_void_mm3=intentional_roof_void,native_valid=True,solids=1);assert max(post[k] for k in ['after_plate_overlap_mm3','actual_screw_overlap_mm3','wall_guard_missing_mm3','roof_guard_missing_mm3','roof_cap_guard_missing_mm3'])<1e-6,post;body=z;rows.append(dict(**pre,**{('after_'+n if n in pre else n):v for n,v in post.items()}));print(rows[-1],flush=True)
 after_marker=vol(bcommon(body,M));assert abs(before_marker-after_marker)<1e-7;above=[bcommon(t,cq.Solid.makeBox(400,250,20,V(-200,-125,0))) for t in plates];final_ov=[ov(body,t)for t in above];assert max(final_ov)<1e-6;step=o/(h+'-plate-sockets.step');mesh=o/(h+'-plate-sockets.stl');cq.exporters.export(body,str(step));body.exportStl(str(mesh),.035,.12,relative=False);report=dict(part=h,source_case_sha256=sha(src),actual_source_plate_sha256=[sha(k.plate_proof/f'plate-{i}-world.step')for i in range(2)],rows=rows,marker_before_mm3=before_marker,marker_after_mm3=after_marker,actual_abovefloor_plate_overlaps_mm3=final_ov,native_valid=True,solids=1,volume_mm3=body.Volume(),step_sha256=sha(step),mesh_sha256=sha(mesh),scope='full wide36 source lower/rim/crossover plus actual five broad mount receiving sockets; no wiring, direct seam M4, battery/door/controller or physical print claim');(o/'fit.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()
