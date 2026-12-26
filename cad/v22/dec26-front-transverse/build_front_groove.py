"""Native exact source transverse groove tool and optional actual side successor."""
import argparse,sys,json
from pathlib import Path
import cadquery as cq
P=Path(__file__).resolve().parent;sys.path[:0]=[str(P/'wiring-native'),str(P)]
from source_front_transverse_groove import tool,guards,FrontGroove
from row_route_native import load,cut
def main():
 a=argparse.ArgumentParser();a.add_argument('--out',required=True,type=Path);a.add_argument('--input-native-case',type=Path);a.add_argument('--side',choices=['left','right','center']);k=a.parse_args();o=k.out;o.mkdir(parents=True,exist_ok=True);t,m=tool();g=guards(t);assert m.get('fillet_edges')==6 and m.get('chamfer_edges')==2, m;assert all(x['mm3']==0 for x in g['marker_overlaps']) and not g['nominal_14mm_switch_seat_overlaps'] and not g['source_cap_pocket_overlaps'],g
 cq.exporters.export(t,str(o/'source-front-transverse-groove-tool.step'));t.exportStl(str(o/'source-front-transverse-groove-tool.stl'),.025,.1);r=dict(method=m,volume_mm3=t.Volume(),guards=g)
 if k.input_native_case:
  assert k.side; b=load(k.input_native_case);q=cut(b,t);assert q.isValid() and len(q.Solids())==1; r['actual_successor']=dict(side=k.side,removed_mm3=b.Volume()-q.Volume(),valid=True,solids=1,final_mm3=q.Volume());cq.exporters.export(q,str(o/f'{k.side}-source-front-groove.step'));q.exportStl(str(o/f'{k.side}-source-front-groove.stl'),.025,.1)
 (o/'build-report.json').write_text(json.dumps(r,indent=2))
if __name__=='__main__':main()
