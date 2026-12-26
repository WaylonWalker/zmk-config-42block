"""Actual native functional right source successor. Supply only source-generated
CAD prior front-before-thumb and source-native cavity tools. Core supports
intentionally separate. Later source Sketch74 junction chamfer/fillets caveat.
No original STEP/STL or mesh repair."""
import sys,argparse,json
from pathlib import Path
import cadquery as cq
P=Path(__file__).resolve().parent;S=P.parent/'dec26-thumb-stacked-right';sys.path[:0]=[str(S/'wiring-native'),str(S)]
from row_route_native import load,cut,fastover
from thumb_stacked_native import tools,guard
def main():
 a=argparse.ArgumentParser();a.add_argument('--native-before-thumb',required=True,type=Path)
 for n in ['access67','access68','access73','connector74','terminal-bus','controller']:a.add_argument('--'+n,required=True,type=Path)
 a.add_argument('--out',required=True,type=Path);k=a.parse_args();o=k.out;o.mkdir(parents=True,exist_ok=True);b=load(k.native_before_thumb);ns=['access67','access68','access73','connector74','terminal_bus','controller'];ts=[load(getattr(k,n)) for n in ns];assert all(t.isValid() and len(t.Solids())==1 for t in ts);_,_,thumb=tools('right');g=guard(thumb,'right');ov=[fastover(t,thumb) for t in ts];assert max(ov)<1e-8;c=cut(b,*ts);assert c.isValid() and len(c.Solids())==1;cq.exporters.export(c,str(o/'right-source-access-controller-before-thumb.step'));q=cut(c,thumb);assert q.isValid() and len(q.Solids())==1;cq.exporters.export(q,str(o/'right-source-access-controller-functional.step'));q.exportStl(str(o/'right-source-access-controller-functional.stl'),.015,.08,relative=False);(o/'build-report.json').write_text(json.dumps(dict(valid=True,solids=1,removed_before_thumb_mm3=b.Volume()-c.Volume(),final_native_mm3=q.Volume(),source_cutter_thumb_common_mm3=ov,source_thumb_guard=g),indent=2))
if __name__=='__main__':main()
