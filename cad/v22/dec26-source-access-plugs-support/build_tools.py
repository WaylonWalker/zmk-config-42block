"""Source-only verified positive cover plugs, native final equivalent cavity
tools, separate optional source-authored removable support cores and pins.
No original CAD/mesh operands. Actual case and M4 integration separate."""
import argparse,sys,json
from pathlib import Path
import cadquery as cq
P=Path(__file__).resolve().parent;sys.path[:0]=[str(P/'wiring-native'),str(P)]
from source_front_access import Access,controls
from source_access_stepped import build
from source_access_parallel_offset import parallel_tool
from source_right_retained_core import tool as core90
from source_support_sketch84 import core,pins
from source_controller_access_connector import tool as connector74
from row_route_native import cut
def main():
 a=argparse.ArgumentParser();a.add_argument('--out',required=True,type=Path);o=a.parse_args().out;o.mkdir(parents=True,exist_ok=True);sh={};rows=[]
 for p in [q for q in controls() if q.name!='sketch67']+[Access('sketch73',(127.,-45.),30.,12.,-90.,14.,'right')]:
  s,plug,m=build(p);f,st=parallel_tool(p,mouth=True);sh[p.name+'-retained-source-plug']=plug;sh[p.name+'-stepped-positive-source-tool']=s;sh[p.name+'-final-access-source-tool']=f;rows.append(dict(name=p.name,plug_mm3=plug.Volume(),source_equivalence=m,offset_cavity_mm3=f.Volume()))
 a,b=pins();r,sl=core();q,_=core90();c=connector74();sh.update({'sketch84-controller-removable-source-core-exact':r,'sketch90-right-retained-core-source-tool':q,'sketch86-removal-slot-tool':sl,'sketch81-controller-source-pin':a,'sketch92-outboard-source-pin':b,'sketch74-controller-access-connector-tool':c})
 assert cut(r,sh['sketch73-final-access-source-tool']).Volume()==0;assert cut(q,sh['sketch68-final-access-source-tool']).Volume()==0
 for n,z in sh.items():assert z.isValid() and len(z.Solids())==1;cq.exporters.export(z,str(o/(n+'.step')));z.exportStl(str(o/(n+'.stl')),.025,.1)
 (o/'build-report.json').write_text(json.dumps(dict(rows=rows,support84_volume_mm3=r.Volume(),support90_volume_mm3=q.Volume()),indent=2))
if __name__=='__main__':main()
