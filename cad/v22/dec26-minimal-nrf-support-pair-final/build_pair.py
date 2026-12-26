"""Native optional co-print support pair: recommended no-hole lightweight
main controller support and lower support trimmed against actual native
functional case roof band. No source case geometry changed. Preserve global
world coordinates and separate output STEP/STLs. Supply actual source-native
functional right STEP, never original reference."""
import argparse,sys,json
from pathlib import Path
import cadquery as cq
P=Path(__file__).resolve().parent;sys.path[:0]=[str(P/'wiring-native'),str(P)]
from row_route_native import V,load,intersect,fuse,fastover
from minimal_controller_support_variant import variant
from minimal_main_no_hole import core
from minimal_lower_roof_trim import trim
def lower_base():
 q=cq.Solid.makeBox(12,28,7.8,V(134,-74,0));q=q.fillet(2,[e for e in q.Edges() if e.BoundingBox().zlen>7.79]);return q.chamfer(1,None,[e for e in q.Edges() if abs(e.BoundingBox().zmin)<1e-6 and abs(e.BoundingBox().zmax)<1e-6])
def main():
 a=argparse.ArgumentParser();a.add_argument('--actual-native-right-case',required=True,type=Path);a.add_argument('--out',required=True,type=Path);k=a.parse_args();o=k.out;o.mkdir(parents=True,exist_ok=True)
 main,mm=variant(core(),146,175,-72,-48,13.8)
 b=lower_base();initial,_=variant(b,134,146,-74,-46,7.8);fs=[f for f in initial.Faces() if abs(f.BoundingBox().zmin-7.8)<1e-6 and abs(f.BoundingBox().zmax-7.8)<1e-6];f=fuse(fs[0],*fs[1:]).clean();assert len(f.Faces())==1;f=f.Faces()[0];band=cq.Solid.extrudeLinear(f.outerWire().translate((0,0,.2)),[q.translate((0,0,.2)) for q in f.innerWires()],V(0,0,.02));case=load(k.actual_native_right_case);actual_band=intersect(case,band);assert actual_band.isValid() and len(actual_band.Solids())==1
 lower,lm=trim(b,actual_band);assert main.isValid() and lower.isValid() and len(main.Solids())==len(lower.Solids())==1 and fastover(main,lower)==0
 for n,q in [('MAIN-nrf-roof-support',main),('LOWER-nrf-roof-support',lower)]:cq.exporters.export(q,str(o/(n+'.step')));q.exportStl(str(o/(n+'.stl')),.025,.1)
 cq.exporters.export(cq.Compound.makeCompound([main,lower]),str(o/'SUPPORTS-separate-bodies.step'));(o/'build-report.json').write_text(json.dumps(dict(main_mm3=main.Volume(),lower_mm3=lower.Volume(),main=mm,lower=lm,pair_overlap_mm3=0),indent=2))
if __name__=='__main__':main()
