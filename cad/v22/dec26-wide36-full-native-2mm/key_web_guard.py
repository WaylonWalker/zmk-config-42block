"""Native source-key pair minimum cavity separation preflight for actual wide36.
Use fresh same-run V9a cutter and authored pose; scope clipped Z intervals only.
No original reference geometry; source intentionally overlapping cap clearances
not treated as wall failure. Final trace/socket/seam-specific guards separate.
"""
import argparse,sys,json,math
from pathlib import Path
import cadquery as cq
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
V=cq.Vector

def main():
 a=argparse.ArgumentParser();a.add_argument('--source',type=Path,required=True);a.add_argument('--prepare',type=Path,required=True);a.add_argument('--out',type=Path,required=True);k=a.parse_args();sys.path.insert(0,str(k.source.resolve()));from family import build_layout;from family_proof import placed,common,valid
 mx=cq.importers.importStep(str(k.prepare/'lower-native-full.step')).solids().val();ks=build_layout('wide36');assert valid(mx);result=[]
 for z0,z1 in [(0,2.6),(2.6,3.35),(3.35,7.35),(7.35,8.35),(8.35,10.1)]:
  q=common(mx,cq.Solid.makeBox(60,60,z1-z0,V(-30,-30,z0)));assert q.isValid();bb=q.BoundingBox();rad=math.hypot(max(abs(bb.xmin),abs(bb.xmax)),max(abs(bb.ymin),abs(bb.ymax)));cutters=[]
  for h,sg in [('left',-1),('right',1)]:
   for i,c in enumerate(ks):cutters.append((h,i+1,c,placed(q,c,h)))
  rows=[]
  for i,(h,j,c,u) in enumerate(cutters):
   for hh,jj,d,v in cutters[i+1:]:
    if math.hypot((c['x'] if h=='right' else -c['x'])-(d['x'] if hh=='right' else -d['x']),c['y']-d['y'])>2*rad+3:continue
    gap=u.distance(v);row=dict(a=[h,j],b=[hh,jj],minimum_void_separation_mm=gap)
    if gap<1e-7:row['positive_overlap_mm3']=common(u,v).Volume()
    rows.append(row)
  r=dict(z_interval=[z0,z1],neighbor_pairs=len(rows),min_separation_mm=min(x['minimum_void_separation_mm'] for x in rows),closest=sorted(rows,key=lambda x:x['minimum_void_separation_mm'])[:10],intersecting=[x for x in rows if x.get('positive_overlap_mm3',0)>1e-9]);print(r,flush=True);result.append(r);k.out.write_text(json.dumps(dict(rows=result,scope='exact native cavity-to-cavity Euclidean separation in each Z band; no case exterior, seam, actual wire routes, marker wall or print claim'),indent=2))
if __name__=='__main__':main()
