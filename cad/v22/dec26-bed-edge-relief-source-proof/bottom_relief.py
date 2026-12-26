"""True native .3mm 45deg bed-facing outer perimeter relief on source stock,
prior to seam/key cuts. Derived native material-loss tool transfers exactly that
feature onto current source-born actual variant, with seating contacts guarded.
No imported owner geometry, mesh repair, or arbitrary internal feature changes.
"""
import argparse,json,hashlib,sys
from pathlib import Path
import cadquery as cq
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut,BRepAlgoAPI_Common
V=cq.Vector

def cut(a,*b):return a._bool_op((a,),b,BRepAlgoAPI_Cut(),parallel=False)
def common(a,*b):return a._bool_op((a,),b,BRepAlgoAPI_Common(),parallel=False)
def vol(q):return q.Volume() if q.Solids() else 0.
def valid(q):assert q.isValid() and len(q.Solids())==1,(q.isValid(),len(q.Solids()));return q
def load(p):return valid(cq.importers.importStep(str(p)).solids().val())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def bb(s):b=s.BoundingBox();return [b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax]
def stock_relief(s,d=.3):
 # Source full outer blank only; its Z0 face has one outer wire and no holes.
 f=[f for f in s.Faces()if abs(f.BoundingBox().zmin)<1e-7 and abs(f.BoundingBox().zmax)<1e-7 and f.normalAt().z<-.999999];assert len(f)==1 and len(f[0].innerWires())==0;es=f[0].outerWire().Edges();assert len(es)>0 and all(abs(e.BoundingBox().zmin)<1e-7 and abs(e.BoundingBox().zmax)<1e-7 for e in es)
 result=valid(s.chamfer(d,None,es));delta=valid(cut(s,result));added=vol(cut(result,s));assert added<1e-8 and delta.BoundingBox().zmax<=d+1e-6 and delta.BoundingBox().zmin>=-1e-6;report=dict(chamfer_mm=d,orientation='true .3mm×45deg source bed-facing outer perimeter only',selected_outer_bottom_edges=len(es),source_volume_mm3=s.Volume(),modified_volume_mm3=result.Volume(),exact_removed_mm3=delta.Volume(),exact_added_mm3=added,removed_bounding_box_mm=bb(delta),native_before_after_valid=True,solids=1,upper_features_unchanged='all material loss contained Z0..0.3, no seam or key/sockets present in source feature')
 return result,delta,report

def contact_witness(plate):
 fs=[f for f in plate.Faces()if abs(f.BoundingBox().zmin)<1e-6 and abs(f.BoundingBox().zmax)<1e-6 and f.normalAt().z>.999999]
 assert fs;sol=[cq.Solid.extrudeLinear(f.outerWire(),f.innerWires(),V(0,0,.02)) for f in fs];return cq.Compound.makeCompound(sol)
def ov(a,b):
 A,B=a.BoundingBox(),b.BoundingBox()
 if any(getattr(A,k+'max')<getattr(B,k+'min')-1e-7 or getattr(B,k+'max')<getattr(A,k+'min')-1e-7 for k in ['x','y','z']):return 0.
 return vol(common(a,b))
def main():
 a=argparse.ArgumentParser();a.add_argument('--family-source',type=Path,required=True);a.add_argument('--existing-proof',type=Path,required=True);a.add_argument('--plate-proof',type=Path,required=True);a.add_argument('--out',type=Path,required=True);k=a.parse_args();o=k.out;o.mkdir(parents=True,exist_ok=False);sys.path.insert(0,str(k.family_source.resolve()));from family import build_stock,build_layout;from family_proof import placed
 stock,_=build_stock('wide36');new,delta,r=stock_relief(stock);cq.exporters.export(new,str(o/'wide36-native-stock-bottom-relief.step'));new.exportStl(str(o/'wide36-native-stock-bottom-relief.stl'),.025,.1,relative=False);cq.exporters.export(delta,str(o/'native-bottom-perimeter-relief-tool.step'));delta.exportStl(str(o/'native-bottom-perimeter-relief-tool.stl'),.015,.08,relative=False)
 plates=[load(k.plate_proof/f'plate-{i}-world.step') for i in range(2)];witness=[contact_witness(p) for p in plates];r['plate_seating_positive_datum_witness_z_mm']=[0,.02];r['plate_seating_witness_overlap_with_relief_mm3']=[ov(delta,w) for w in witness];assert max(r['plate_seating_witness_overlap_with_relief_mm3'])<1e-7,r
 # Complete exact native source marker guard and intended profile protection.
 markers=[placed(cq.Solid.makeCylinder(.025,.25,V(-.635,3.81,2.35)),c,h)for h in ['left','right']for c in build_layout('wide36')];r['source_36_marker_overlaps_mm3']=[ov(delta,m)for m in markers];assert max(r['source_36_marker_overlaps_mm3'])==0
 (o/'native-bottom-relief-stock-proof.json').write_text(json.dumps(r,indent=2));print('STOCK',r,flush=True)
 # Actual local marked left palm lobe edge, from source-native post-socket case.
 src=k.existing_proof/'left-v2'/'left-plate-sockets.step';old=load(src);roi=cq.Solid.makeBox(15,20,23,V(-113,-100,-.001));loc=valid(common(old,roi));t=common(delta,roi);assert t.isValid() and vol(t)>0;z=valid(cut(loc,t));actual=valid(cut(loc,z));outside=vol(cut(actual,t));add=vol(cut(z,loc));assert max(outside,add)<1e-7;rep=dict(source_native_actual_case_sha256=sha(src),scope='actual source-native left marked palm lobe local CAD proof; full variant not yet modified',local_bounds_mm=bb(loc),native_removed_mm3=actual.Volume(),removed_outside_source_tool_mm3=outside,added_material_mm3=add,removed_bounds_mm=bb(actual),contact_witness_before_after_delta_mm3=[ov(loc,w)-ov(z,w) for w in witness]);assert max(map(abs,rep['contact_witness_before_after_delta_mm3']))<1e-7
 for n,s in [('marked-left-case-before',loc),('marked-left-case-after',z),('marked-left-native-relief-loss',actual)]:cq.exporters.export(s,str(o/(n+'.step')));s.exportStl(str(o/(n+'.stl')),.015,.08,relative=False)
 (o/'marked-local-proof.json').write_text(json.dumps(rep,indent=2));print('LOCAL',rep,flush=True)
if __name__=='__main__':main()
