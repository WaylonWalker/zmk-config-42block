"""Local BRep audit of actual delivered source-native R1 relief; avoid
whole-body boolean ambiguity by explicit local extraction and tool scope."""
from pathlib import Path
import sys,json,math
import cadquery as cq
from OCP.OSD import OSD_ThreadPool
OSD_ThreadPool.DefaultPool_s().SetNbDefaultThreadsToLaunch(1)
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D/'lower_v9'))
from serial_ops import cut,intersect
from raw_audit import audit
V=cq.Vector
p=Path(sys.argv[1]).resolve()
def ld(n):return cq.importers.importStep(str(p/(n+'.step'))).val()
def valid(s):assert s.isValid() and len(s.Solids())>=1;return s
def v(s):return sum(q.Volume()for q in s.Solids())
def b(s):a=s.BoundingBox();return [a.xmin,a.xmax,a.ymin,a.ymax,a.zmin,a.zmax]
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def co(a,b0):
 aa,bb=b(a),b(b0)
 if any(aa[i+1]<bb[i] or bb[i+1]<aa[i] for i in (0,2,4)):return 0.
 return v(intersect(a,b0))
def tube(a,b,r):
 a,b=V(*a),V(*b);d=b-a;return cq.Solid.makeCylinder(r,d.Length,a,d.normalized())
old=valid(ld('baseline'));new=valid(ld('R1-native-loft-ruled'));tool=valid(ld('R1-native-loft-ruled-tool'));n=valid(ld('V9a'))
print('loaded',flush=True)
crop=box(114,120,54,59,-.1,2.15);o=valid(intersect(old,crop));q=valid(intersect(new,crop))
d=valid(intersect(o,tool))
print('local',v(o),v(q),v(d),b(d),flush=True)
# Difference verified in this localized source neighborhood only. Tool cannot
# touch material outside its exact native bounding box.
R=dict(scope='actual delivered local native BRep crop plus source marker/row guards; no full keyboard change',tool_bounds=b(tool),actual_removed_local_volume=v(d),actual_old_local_volume=v(o),actual_new_local_volume=v(q),actual_body_delta_mm3=old.Volume()-new.Volume(),actual_local_add_mm3=v(cut(q,o)),actual_local_remove_mm3=v(cut(o,q)),actual_changed_bounds=b(d))
print('delta',R,flush=True)
keys=[(108,46),(127,42)]
R['protected_key_footprint_overlap_mm3']=[co(d,box(x-9.2,x+9.2,y-10,y+10,0,10.1))for x,y in keys]
R['changed_to_source_V9a_void_overlap_mm3']=[co(d,n.translate((x,y,0)))for x,y in keys]
R['changed_to_source_V9a_void_clearance_mm']=[d.distance(n.translate((x,y,0)))for x,y in keys]
R['upper_z2_1_overlap']=co(tool,box(96,140,32,69,2.1,10.1))
marks=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2))for x,y in keys]
R['marker_expected']=marks[0].Volume();R['marker_before']=[co(old,m)for m in marks];R['marker_after']=[co(new,m)for m in marks]
print('guards',R,flush=True)
# Source conservative Ø1.3 guard z.65 and bare Ø.511 wire: entire local
# bend cylinder parts, actual continuous miter. Exact source path unchanged.
points=[(97.2,60,.65),(116.2,60,.65),(116.2,56,.65),(135.2,56,.65)]
w=cq.Wire.assembleEdges([cq.Edge.makeLine(V(*a),V(*z))for a,z in zip(points,points[1:])])
for r in (.65,.511/2):
 g=cq.Solid.sweep(cq.Wire.makeCircle(r,V(*points[0]),V(1,0,0)),[],w,makeSolid=True,isFrenet=False,transitionMode='right')
 t=valid(intersect(g,crop));R[f'local_row_guard_{r*2:g}mm_before']=co(o,t);R[f'local_row_guard_{r*2:g}mm_after']=co(q,t)
 print('wire',r,R[f'local_row_guard_{r*2:g}mm_before'],R[f'local_row_guard_{r*2:g}mm_after'],flush=True)
R['raw_baseline']=audit(p/'baseline.stl');R['raw_new']=audit(p/'R1-native-loft-ruled.stl')
(p/'local-final-audit.json').write_text(json.dumps(R,indent=2)+'\n');print(json.dumps(R,indent=2),flush=True)
