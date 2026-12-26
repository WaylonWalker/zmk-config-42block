"""Open, three-plane insert-setting cradle. Exact R04 source only; no coupon edits.
Usage: python build_cradle.py /path/to/compact-label-r04/bundle ./out
Native CadQuery solids; all source dimensions mm.
"""
import sys,json,hashlib,math
from pathlib import Path
from dataclasses import replace
import cadquery as cq
from cadquery import Vector as V
SRC=Path(sys.argv[1]); OUT=Path(sys.argv[2]);OUT.mkdir(parents=True,exist_ok=True)
sys.path[:0]=[str(SRC/'source-repo/cad/v22/dec26-determinate-alignment-coupon'),str(SRC/'source-repo/cad/v22/dec26-common-m4-station-dfm')]
from determinate import P,box
from raw_audit import raw
p=replace(P(),insert_len=6.,insert_od=6.01,tip_extra=1.4)
step=SRC/'proof/TMK-9006-R04-compact.step'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(step)=='bf7cb5e78a4b3e0651637eb17dda361a1eae8f7e909062008f9d0cba06a42b08'
side=cq.importers.importStep(str(step)).val();assert side.isValid() and len(side.Solids())==1
corner=V(p.right_x,p.half_y,p.h)
plane=cq.Plane(corner,p.u,-p.n)
floor=3.
def to_jig(a):return plane.toLocalCoords(a).translate((0,0,floor))
def loc(a):return plane.toLocalCoords(a)+V(0,0,floor)
def vol(a):return sum(s.Volume(1e-7)for s in a.Solids())
def ov(a,b):return vol(a.intersect(b))
def octobox(x0,x1,y0,y1,z0,z1,r=2):
 return cq.Workplane('XY').polyline([(x0+r,y0),(x1-r,y0),(x1,y0+r),(x1,y1-r),(x1-r,y1),(x0+r,y1),(x0,y1-r),(x0,y0+r)]).close().extrude(z1-z0).val().translate((0,0,z0))
# 36x39 base, 36x28 body. Since x+, y+, z+ are the only three seating planes,
# no opposing wall, undercut or tight hole traps the actual part; upward removal
# releases every plane. Chamfered base corners and label land face upward.
base=octobox(-18,18,-24,15,0,3)
stock=octobox(-18,18,-13,15,0,10)
# A convex three-plane void. Bounding finite far sides are NEVER near the fixture.
void=to_jig(box(-100,p.right_x,-100,p.half_y,-100,p.h))
# Avoid point-bottom sensitivity via 0.8mm radial corner-relief drill, blind below
# datum meeting point: recess removes only material locally, no added overhang.
# Relief cylinder open to growing pocket; deliberately no cylindrical tool guide.
relief=cq.Solid.makeCylinder(.8,8,V(0,0,2.2))
body=base.fuse(stock).clean().cut(void,relief).clean()
label=cq.Workplane('XY').workplane(offset=2.5).text('TMK-J01 R01',5.0,.6,combine=False,font='DejaVu Sans Mono',kind='bold').translate((0,-18.5,0)).val()
assert max(v.BoundingBox().ymax for v in label.Solids())<-13.2
part=body.cut(label).clean()
assert part.isValid() and len(part.Solids())==1
s=to_jig(side)
assert ov(part,s)<1e-6
# Native contact area with all three true exterior assembly planes, via face section.
contacts={}
for name,normal in [('X',(1,0,0)),('Y',(0,1,0)),('Z',(0,0,1))]:
 faces=[f for f in side.Faces() if f.geomType()=='PLANE' and f.normalAt().dot(V(*normal))>.99999 and f.Area()>100]
 areas=[sum(ff.Area() for ff in to_jig(f).intersect(part).Faces()) for f in faces]
 contacts[name]=max(areas,default=0)
 assert contacts[name]>3,(name,contacts)
# Opening approach along outward actual bore axis. R7 is a conservative illustration,
# not a measured tip diameter; user must verify actual hot tool envelope.
seat=loc(p.s+p.n*p.grip)
approach=cq.Solid.makeCylinder(7.,45,V(seat.x,seat.y,seat.z-2))
assert ov(approach,part)<1e-6
for dz in [.25,1.,3.,10.,25.,40.]:
 assert ov(s.translate((0,0,dz)),part)<1e-6
# The seating cut cavity grows with every upward layer: no horizontal roof.
# Text engravings also open up and are above continuous flat stock.
# Explicit tessellated raw output validation.
name='TMK-J01-R01-insert-cradle'
stp=OUT/(name+'.step');stl=OUT/(name+'.stl')
cq.exporters.export(part,str(stp));part.exportStl(str(stl),.03,.10,relative=False)
r=raw(stl);assert r['pass'],r
ramp_normal=V(-1,0,-1).normalized()
report=dict(source_sha256=sha(step),source_id='TMK-9006-R04',fixture_id='TMK-J01 R01 (provisional)',fixture_bounds_mm=[36,39,10],fixture_volume_mm3=vol(part),native_valid=part.isValid(),native_solids=len(part.Solids()),contact_mm2=contacts,part_overlap_mm3=ov(part,s),tool_clearance_overlap_mm3=ov(approach,part),approach_example_radius_mm=7,approach_lower_z_mm=seat.z-2,tool_vertical_free_space_over_fixture_mm=seat.z-2-10,axis_local=plane.toLocalCoords(p.n*-1+corner).toTuple(),ramp_vs_bore_tilt_deg=math.degrees(ramp_normal.getAngle(-p.n)),seat_local_mm=seat.toTuple(),raw=r,files={f.name:sha(f)for f in [stp,stl]},limits='Nominal native geometry only; not physical fit, square press, measured tip, or heat load verification. No locator/pilot/coupon edits.',support_free_intent='Nested open cavity formed only by 3 outward-upward halfspaces; relief and engraving open upward, outer stock vertical. No roof.')
(OUT/'audit.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
# Mesh native assembled pose for illustrative render; coupon itself never re-exported for printing.
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
fig=plt.figure(figsize=(12,5.6),facecolor='#f3f6fa')
def mesh(ax,q,color):
 vs,ts=q.tessellate(.09,.15);v=np.array([a.toTuple() for a in vs]);polys=v[np.array(ts)]
 normals=np.cross(polys[:,1]-polys[:,0],polys[:,2]-polys[:,0]);normals=normals/np.maximum(1e-12,np.linalg.norm(normals,axis=1))[:,None]
 from matplotlib.colors import to_rgb
 shade=.65+.35*np.abs(normals@np.array([.45,-.5,.74]));colors=np.clip(np.array(to_rgb(color))*shade[:,None],0,1)
 ax.add_collection3d(Poly3DCollection(polys,facecolors=colors,edgecolors='none'))
for i,show in enumerate([False,True],1):
 ax=fig.add_subplot(1,2,i,projection='3d',computed_zorder=True)
 mesh(ax,part,'#37669d')
 if show:
  mesh(ax,s,'#e9bd4b')
  ax.plot([seat.x,seat.x],[seat.y,seat.y],[seat.z+1,seat.z+12],color='#bc3326',linewidth=3)
  ax.quiver(seat.x,seat.y,seat.z+10,0,0,-8,color='#bc3326',arrow_length_ratio=.2,linewidth=2)
 ax.set(xlim=(-23,23),ylim=(-27,19),zlim=(0,42 if show else 25))
 ax.set_box_aspect((46,46,42 if show else 25));ax.view_init(elev=34,azim=-60);ax.set_axis_off()
 ax.set_title('01  |  PRINTED CRADLE' if not show else '02  |  R04 IN SETTING POSE',fontsize=14,fontweight='bold',color='#18324c')
fig.suptitle('Heat-set insert fixture  ·  TMK-J01 R01',fontsize=20,fontweight='bold',color='#18324c',y=.98)
fig.text(.5,.04,'Three exterior faces establish the bore axis. Tool moves vertically; do not touch the plastic cradle with the hot tip.',ha='center',fontsize=11,color='#34475a')
fig.subplots_adjust(left=0,right=1,bottom=.08,top=.88,wspace=-.06);fig.savefig(OUT/'native-usage.png',dpi=180,bbox_inches='tight')
