"""Native source right broad and thumb cuts commute exact0, fresh thumb
after broad in one process avoids STEP roundtrip source thumbs mesher artifacts.
No dimension edits, no reference original geometry, no mesh postprocessing."""
import argparse,sys,json
from pathlib import Path
import cadquery as cq
P=Path(__file__).resolve().parent;T=P.parent/'dec26-thumb-stacked-right';sys.path[:0]=[str(T/'wiring-native'),str(T)]
from row_route_native import load,cut,intersect,fastover,V
from thumb_stacked_native import tools,guard
def main():
 a=argparse.ArgumentParser();a.add_argument('--prior-native-regular',required=True,type=Path);a.add_argument('--native-front-tool',required=True,type=Path);a.add_argument('--out',required=True,type=Path);k=a.parse_args();o=k.out;o.mkdir(parents=True,exist_ok=True);b=load(k.prior_native_regular);t=load(k.native_front_tool);_,_,thu=tools('right');g=guard(thu,'right');ov=fastover(t,thu);assert ov<1e-8;bb=b.BoundingBox();box=cq.Solid.makeBox(bb.xlen+4,bb.ylen+4,bb.zlen+4,V(bb.xmin-2,bb.ymin-2,bb.zmin-2));q=intersect(t,box);assert q.isValid() and len(q.Solids())==1;c=cut(b,q);assert c.isValid() and len(c.Solids())==1;cq.exporters.export(c,str(o/'right-source-front-before-thumb.step'));f=cut(c,thu);assert f.isValid() and len(f.Solids())==1;cq.exporters.export(f,str(o/'right-source-front-before-fresh-thumb.step'));f.exportStl(str(o/'right-source-front-before-fresh-thumb.stl'),.015,.08,relative=False)
 (o/'build-report.json').write_text(json.dumps(dict(native_valid=True,solids=1,source_tool_common_mm3=ov,native_final_mm3=f.Volume(),source_guard=g),indent=2))
if __name__=='__main__':main()
