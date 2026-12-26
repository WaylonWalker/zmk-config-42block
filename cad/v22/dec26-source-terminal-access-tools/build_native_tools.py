"""Basic native authored tool export only, no actual case operation."""
import sys,argparse,json
from pathlib import Path
import cadquery as cq
P=Path(__file__).resolve().parent;sys.path[:0]=[str(P/'wiring-native'),str(P)]
from source_right_outboard_tray import Bus,tray,access,authored_extensions,guard_tools
from source_front_access import controls,Access,tool
from row_route_native import fuse
def main():
 a=argparse.ArgumentParser();a.add_argument('--out',type=Path,required=True);o=a.parse_args().out;o.mkdir(parents=True,exist_ok=True);t,m=tray();s,n=access();assert m.get('source_edge_count')==2;u=fuse(t,s,*[q for _,q in authored_extensions()]);g=guard_tools(u);assert u.isValid() and len(u.Solids())==1
 shapes={'source-right-outboard-tray-tool':t,'source-right-outboard-access-tool':s,'source-right-outboard-bus-combined-tool':u};shapes.update({p.name+'-front-access-source-tool':tool(p) for p in (*controls(),Access('sketch73',(127.,-45.),30.,12.,-90.,14.,'right'))})
 for name,q in shapes.items():assert q.isValid() and len(q.Solids())==1;cq.exporters.export(q,str(o/(name+'.step')));q.exportStl(str(o/(name+'.stl')),.025,.1)
 (o/'build-report.json').write_text(json.dumps(dict(tray=m,access=n,source_guard=g,volumes_mm3={n:s.Volume() for n,s in shapes.items()},status='basic source tool review only: exact final pocket/neck/case cut not established'),indent=2))
if __name__=='__main__':main()
