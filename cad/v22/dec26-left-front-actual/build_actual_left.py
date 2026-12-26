"""Actual source native left broad front successor. Cut tool is exact source
native generator from sibling checkpoint, never an owner original. Clip to
current native case bbox +2mm margin without changing overlap. Mesh direct
from unchanged STEP readback absolute .015/.08, no mesh repair.
"""
import argparse,sys,json
from pathlib import Path
import cadquery as cq
from OCP.BRepTools import BRepTools
P=Path(__file__).resolve().parent;S=P.parent/'dec26-front-transverse';sys.path[:0]=[str(S/'wiring-native'),str(S)]
from row_route_native import load,cut,intersect,V
def main():
 a=argparse.ArgumentParser();a.add_argument('--native-case',required=True,type=Path);a.add_argument('--native-tool',required=True,type=Path);a.add_argument('--out',required=True,type=Path);k=a.parse_args();o=k.out;o.mkdir(parents=True,exist_ok=True);b=load(k.native_case);t=load(k.native_tool);bb=b.BoundingBox();box=cq.Solid.makeBox(bb.xlen+4,bb.ylen+4,bb.zlen+4,V(bb.xmin-2,bb.ymin-2,bb.zmin-2));u=intersect(t,box);assert u.isValid() and len(u.Solids())==1;q=cut(b,u);assert q.isValid() and len(q.Solids())==1;p=o/'left-source-front-groove-cropped-cutter.step';cq.exporters.export(q,str(p));r=load(p);assert r.isValid() and len(r.Solids())==1;BRepTools.Clean_s(r.wrapped);r.exportStl(str(o/'left-source-front-absolute-retess.stl'),.015,.08,relative=False);(o/'build-report.json').write_text(json.dumps(dict(valid=True,solids=1,removed_mm3=b.Volume()-q.Volume(),native_final_mm3=q.Volume(),readback_mm3=r.Volume(),bounded_tool_mm3=u.Volume()),indent=2))
if __name__=='__main__':main()
