"""Independent raw export and unchanged R04 native placement diagnostic; native render."""
from measured_insert import *
from dataclasses import replace
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.colors import to_rgb
B=Path(sys.argv[1]); O=Path(sys.argv[2])
sys.path[:0]=[str(B/'source-repo/cad/v22/dec26-determinate-alignment-coupon'),str(B/'source-repo/cad/v22/dec26-common-m4-station-dfm')]
from determinate import P
from raw_audit import raw
p=MeasuredInsert();r=replace(P(),insert_len=p.length,insert_od=p.max_od)
names=['measured-maximum-envelope','indicative-knurled-visual']
e,v=[cq.importers.importStep(str(O/(n+'.step'))).val()for n in names]
side_file=B/'proof/TMK-9006-R04-compact.step'
center_file=B/'proof/TMK-9005-R02-compact.step'
assert sha(side_file)=='bf7cb5e78a4b3e0651637eb17dda361a1eae8f7e909062008f9d0cba06a42b08'
side=cq.importers.importStep(str(side_file)).val();center=cq.importers.importStep(str(center_file)).val()
report={'source_side_sha256':sha(side_file),'source_center_sha256':sha(center_file),'nominal_pilot_diameter_mm':r.pilot_r*2,'nominal_straight_remaining_depth_mm':r.tip_extra,'setting_face_parameter_mm':r.grip,'checks':{}}
for name,q in zip(names,[e,v]):
    q=valid(q);w=placed(q,r.s+r.n*r.grip,r.n);mesh=raw(O/(name+'.stl'));assert mesh['pass']
    report['checks'][name]={'raw':mesh,'exact_imported_STEP_bounds_mm':[q.BoundingBox().xlen,q.BoundingBox().ylen,q.BoundingBox().zlen],'nominal_side_interference_mm3_expected_heatset':vol(w.intersect(side)),'nominal_center_interference_mm3':vol(w.intersect(center))}
lead=placed(cylinder(p.lead_od/2,p.patterned_span,p.length),r.s+r.n*r.grip,r.n)
report['indicative_lead_interference_mm3']=vol(lead.intersect(side))
report['limits']='Side melt interference expected; no physical, molten flow, exact thread mating, torque, or tolerance proof. No coupon edited.'
(O/'placement-audit.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2),flush=True)
# Native shape raster from generated BRep tessellation (not imagegen/fake geometry).
fig=plt.figure(figsize=(12,7),facecolor='#f1f4f7')
def render(q,rect,color,elev=24,az=-55):
    a=fig.add_axes(rect,projection='3d')
    # Turn so actual insertion lead faces down and screw entry faces up.
    q=q.rotate((0,0,0),(1,0,0),180).translate((0,0,p.length))
    vs,ts=q.tessellate(.012,.1);x=np.array([i.toTuple()for i in vs]);polys=x[np.array(ts)]
    normal=np.cross(polys[:,1]-polys[:,0],polys[:,2]-polys[:,0]);normal/=np.maximum(np.linalg.norm(normal,axis=1),1e-12)[:,None]
    light=np.array([.35,-.6,.72]);shade=.47+.53*np.clip(normal@light,0,1)
    colors=np.clip(np.array(to_rgb(color))*shade[:,None],0,1)
    a.add_collection3d(Poly3DCollection(polys,facecolors=colors,edgecolors='none'))
    a.set(xlim=(-3.6,3.6),ylim=(-3.6,3.6),zlim=(-.3,6.5));a.set_box_aspect((7.2,7.2,6.8));a.view_init(elev=elev,azim=az);a.set_axis_off();a.set_facecolor('#f1f4f7')
render(v,[.02,.18,.50,.68],'#e5b34b')
render(e,[.53,.25,.36,.54],'#72a0ba',elev=20)
fig.text(.055,.94,'M4 × 6 mm heat-set insert',fontweight='bold',fontsize=27,color='#20374a')
fig.text(.055,.895,'Reusable native hardware reference • measured envelope + indicative knurled geometry',fontsize=13,color='#53697d')
fig.text(.06,.19,'INDICATIVE VISUAL',fontweight='bold',fontsize=16,color='#20374a')
fig.text(.06,.145,'Opposite knurl bands + smooth lead',fontsize=13,color='#53697d')
fig.text(.06,.11,'Band/teeth dimensions adjustable, not certified.',fontsize=11,color='#53697d')
fig.text(.54,.19,'MEASURED MAXIMUM ENVELOPE',fontweight='bold',fontsize=15,color='#20374a')
fig.text(.54,.145,'Ø 6.01 mm × 6.00 mm length',fontsize=15,color='#53697d')
fig.text(.54,.11,'Use for clearance guards, not a pilot cutter.',fontsize=11,color='#53697d')
fig.text(.055,.045,'Photo readings: Ø5.87 other band, Ø5.16 lead (probable). Internal 3.39/4.24 readings indicative only. M4 use verified; thread form not modeled.',fontsize=10.5,color='#53697d')
fig.savefig(O/'measured-insert-native.png',dpi=180,facecolor=fig.get_facecolor())
