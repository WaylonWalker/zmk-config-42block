"""Exact local source-native actual functional right case support/removal
guard intersections. No original operands. Local native case bbox+2mm
margin contains entire support prism. Pins assumed cut before removal."""
import argparse,sys,json
from pathlib import Path
import cadquery as cq
P=Path(__file__).resolve().parent;S=P.parent/'dec26-source-access-plugs-support-v2';sys.path[:0]=[str(S/'wiring-native'),str(S)]
from row_route_native import load,intersect,fastover,V
def main():
 a=argparse.ArgumentParser();a.add_argument('--actual-native-case',required=True,type=Path);a.add_argument('--cores',required=True,type=Path);a.add_argument('--guards',required=True,type=Path);a.add_argument('--out',required=True,type=Path);k=a.parse_args();b=load(k.actual_native_case);r=[]
 for n,sn,gn,pn in [('84','sketch84-controller-removable-source-core-exact','source-support84-continuous-extraction-guard','sketch81-controller-source-pin'),('90','sketch90-right-retained-core-source-tool','source-support90-continuous-extraction-guard','sketch92-outboard-source-pin')]:
  s=load(k.cores/(sn+'.step'));g=load(k.guards/(gn+'.step'));p=load(k.cores/(pn+'.step'));q=g.BoundingBox();clip=cq.Solid.makeBox(q.xlen+4,q.ylen+4,q.zlen+4,V(q.xmin-2,q.ymin-2,q.zmin-2));c=intersect(b,clip);assert c.isValid();r.append(dict(source=n,core_case_positive_overlap_mm3=fastover(s,c),continuous_above_bed_swept_guard_case_overlap_mm3=fastover(g,c),pin_actual_case_positive_overlap_mm3=fastover(p,c),pin_own_core_positive_overlap_mm3=fastover(p,s)))
 assert all(x['core_case_positive_overlap_mm3']==0 and x['continuous_above_bed_swept_guard_case_overlap_mm3']==0 for x in r);k.out.write_text(json.dumps(r,indent=2))
if __name__=='__main__':main()
