"""Optional two small removable source-native supports in rear-down orientation.
Do not change functional sled. Gap .2 and separate print shells; support-only
user calibration required. Actual case and frame no extra material."""
from socket_sled_native_v2 import *
D=R/'out-capture-gap-v2';P=R/'sled-print-support-v1';P.mkdir(exist_ok=True)
sys.path.insert(0,str(S/'macro15'));from raw_mesh_audit_vector import audit
import json
h=Header(mating_face_gap=.75);p=Sled()
q=cq.importers.importStep(str(D/'sled-main-native.step')).val()
ymax=q.BoundingBox().ymax
a=q.rotate((0,0,0),(1,0,0),-90);a=a.translate((0,0,-a.BoundingBox().zmin))
end=h.ys[-1]+h.pitch/2+.4
roof=ymax-end;g=.2
supports=[box(x-2.4,x+2.4,7.4,11.23,0,roof-g)for x in h.xs]
def common(s,t):return sum(x.Volume()for x in s.intersect(t).Solids())
r={'roof_print_z':roof,'gap':g,'supports':[]}
for i,s in enumerate(supports):
 # Move removal horizontally +Y outside frame above open C rail roof. The
 # support never enters actual case; remove at unassembled stage.
 b=s.BoundingBox();guard=box(b.xmin,b.xmax,b.ymin,b.ymax+16,b.zmin,b.zmax)
 info={'support_case_overlap':common(s,a),'exact_gap_mm':s.distance(a),'sweep_outward_overlap_mm3':common(guard,a),'volume_mm3':s.Volume()}
 r['supports'].append(info);print(info,flush=True)
 cq.exporters.export(s,str(P/f'support-{i}.step'));s.exportStl(str(P/f'support-{i}.stl'),.02,.1,relative=False)
comp=cq.Compound.makeCompound([a,*supports]);comp.exportStl(str(P/'frame-plus-two-supports.stl'),.025,.1,relative=False);r['raw']=audit(P/'frame-plus-two-supports.stl')
(P/'native-support-audit.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
