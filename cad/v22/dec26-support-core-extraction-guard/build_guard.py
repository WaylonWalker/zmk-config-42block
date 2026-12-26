"""Continuous plate-off extraction guard for source authored optional core84/90.
Maximum native cross-section prism contains entire chamfered core; downward
continuous translation above-bed remains subset. Pins must be broken, no
physical friction/nozzle assertion. Actual source CAD only."""
import argparse,sys,json
from pathlib import Path
import cadquery as cq
P=Path(__file__).resolve().parent;S=P.parent/'dec26-source-access-plugs-support-v2';sys.path[:0]=[str(S/'wiring-native'),str(S)]
from row_route_native import load,cut,V
from source_right_retained_core import tool
def main():
 a=argparse.ArgumentParser();a.add_argument('--source-dir',required=True,type=Path);a.add_argument('--out',required=True,type=Path);k=a.parse_args();o=k.out;o.mkdir(parents=True,exist_ok=True);d=k.source_dir
 p=cq.Solid.makeBox(8,26,13.8,V(117,-73,0));p=p.fillet(2,[e for e in p.Edges() if e.BoundingBox().zlen>13.79]);_,w=tool();q=cq.Solid.extrudeLinear(w,[],V(0,0,10));q=q.fillet(2,[e for e in q.Edges() if e.BoundingBox().zlen>9.99]);r=[]
 for n,s,c,g in [('84','sketch84-controller-removable-source-core-exact','sketch73-final-access-source-tool',p),('90','sketch90-right-retained-core-source-tool','sketch68-final-access-source-tool',q)]:
  core=load(d/(s+'.step'));cav=load(d/(c+'.step'));a=cut(core,g).Volume();b=cut(g,cav).Volume();assert a==b==0;r.append(dict(source=n,core_subset_prism_mm3=a,guard_outside_cavity_mm3=b));cq.exporters.export(g,str(o/('source-support'+n+'-continuous-extraction-guard.step')))
 (o/'build-report.json').write_text(json.dumps(r,indent=2))
if __name__=='__main__':main()
