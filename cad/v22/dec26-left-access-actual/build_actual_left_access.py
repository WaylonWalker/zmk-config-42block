"""Actual source native left access pockets57/66 after accepted actual
source broad. Tool source from sibling native support/plug/access stage.
No original geometry as operand; no core permanently merged."""
import argparse,sys,json
from pathlib import Path
import cadquery as cq
P=Path(__file__).resolve().parent;S=P.parent/'dec26-source-access-plugs-support';sys.path[:0]=[str(S/'wiring-native'),str(S)]
from row_route_native import load,cut,fastover
def main():
 a=argparse.ArgumentParser();a.add_argument('--native-case',required=True,type=Path);a.add_argument('--source-tool57',required=True,type=Path);a.add_argument('--source-tool66',required=True,type=Path);a.add_argument('--out',required=True,type=Path);k=a.parse_args();o=k.out;o.mkdir(parents=True,exist_ok=True);b=load(k.native_case);x=load(k.source_tool57);y=load(k.source_tool66);ov=fastover(x,y);assert ov<1e-8;q=cut(b,x,y);assert q.isValid() and len(q.Solids())==1;cq.exporters.export(q,str(o/'left-source-front-access-actual.step'));q.exportStl(str(o/'left-source-front-access-actual.stl'),.015,.08,relative=False);(o/'build-report.json').write_text(json.dumps(dict(valid=True,solids=1,removed_mm3=b.Volume()-q.Volume(),final_native_mm3=q.Volume(),source_tool_pair_overlap_mm3=ov),indent=2))
if __name__=='__main__':main()
