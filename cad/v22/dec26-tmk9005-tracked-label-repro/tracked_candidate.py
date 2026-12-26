"""One bounded native marked V3 center successor using shared label helper.
Earlier diagnostic 4mm lettering remains immutable and is not promoted.
Actual source functional coupon geometry preserved by directional native guards.
"""
import sys,json,math,hashlib
from pathlib import Path
from dataclasses import replace
import cadquery as cq
from cadquery import Vector as V
import argparse
P=argparse.ArgumentParser()
P.add_argument('--repo',type=Path,required=True);P.add_argument('--prior-source',type=Path,required=True)
P.add_argument('--helper',type=Path,required=True);P.add_argument('--out',type=Path,required=True)
A=P.parse_args();sys.path[:0]=[str(A.prior_source.resolve()),str(A.helper.resolve())]
from coupon_label_native import v3_center,box,vol,ov,valid,bbox,digest,FONT
from part_label import LabelSpec,Guard,IDENTITY,validate_spec,lines_for,line_shapes,prism,projected_screen,apply_label,export_verified
FONT=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
# Font geometry preflight before any body modification. Source recipe actual
# line text derived by shared helper from explicit fit metadata.
s0=LabelSpec(part_number='TMK-9005',revision='R01',origin=(0,0,2.65),normal=(0,0,1),x_dir=(1,0,0),print_transform=IDENTITY,
  font_family='DejaVu Sans',mode='engraved',size_mm=6.4,depth_mm=.5,stroke_mm=.8,label_format='stacked',revision_offset_y_mm=-7.4,tracking_mm=.8,edge_land_mm=2.,
  fit_profile='standard',clearance_value=.25,clearance_unit='mm',fit_dimension='CLR',print_calibration=True,calibration_with_revision=True,side_mark='C',fit_display='nominal_offset',nominal_reference=.25,signed_delta=0.,side_mark_with_revision=True,
  surface_description='integral coupon-only bed-supported outboard badge; positive-X baseline read from original Z-up top')
text,_=validate_spec(s0);lines=lines_for(s0,text);outlines=line_shapes(FONT,s0,lines);lb=outlines.BoundingBox()
screen=projected_screen(prism(outlines,.55,-.5),[.4,.8])
print('FONT PASS',lines,lb.xlen,lb.ylen,len(screen['components']),flush=True)
# Actual source V3 center and exact mating/hardware guards from immutable source.
old,gs,source=v3_center(A.repo.resolve());B=old.BoundingBox();z=B.zmin+2.65
width=math.ceil(lb.xlen+2*s0.edge_land_mm+.5);height=math.ceil(lb.ylen+2*s0.edge_land_mm+.5)
cx=B.xmin-width/2;cy=(B.ymin+B.ymax)/2;oy=cy-(lb.ymin+lb.ymax)/2
spec=replace(s0,origin=(cx,oy,z))
# Bed-supported badge only on outboard side. Entire historic coupon solid
# remains unchanged; bounds guard spans every witness and functional surface.
original_domain=box(B.xmin,B.xmax,B.ymin,B.ymax,B.zmin,B.zmax)
pad=box(B.xmin-width,B.xmin+.8,cy-height/2,cy+height/2,B.zmin,z)
badge=valid(old.fuse(pad).clean());added=badge.cut(old).clean()
assert vol(old.cut(badge))<1e-7 and ov(added,original_domain)<1e-7
pre={n:ov(added,g)for n,g in gs.items()};assert max(pre.values())<1e-7,pre
faces=[f for f in badge.Faces()if f.geomType()=='PLANE' and abs(f.Center().z-z)<1e-6 and f.normalAt().z>.99 and f.Center().x<B.xmin-1]
assert len(faces)==1,len(faces)
safe=box(B.xmin-width+1.,B.xmin-1.,cy-height/2+1,cy+height/2-1,z-spec.depth_mm-.001,z+.101)
# All functional datum/measurement/seat material protected by complete original
# domain; individual native fastener positives and guards checked separately.
fast=cq.Compound.makeCompound([g for n,g in gs.items()if n!='source_mate'])
guards={'marker':Guard(not_applicable_reason='generic mechanical coupon has no source topology marker'),
 'seat':Guard(solid=original_domain),'mate':Guard(solid=gs['source_mate']),'fastener':Guard(solid=fast),
 'wire':Guard(not_applicable_reason='no wire in generic coupon'),'route':Guard(not_applicable_reason='no wire route; physical separation along +X preserves outboard negative-X badge')}
q,r=apply_label(badge,spec,faces[0],safe,guards,FONT)
protected=q.intersect(original_domain).clean();diff=[vol(old.cut(protected)),vol(protected.cut(old))]
assert max(diff)<1e-7,diff
new=q.cut(old).clean();post={n:ov(new,g)for n,g in gs.items()}
assert max(post.values())<1e-7 and vol(old.cut(q))<1e-7,post
r['coupon_geometry']=dict(scope='TMK-9005 R01 candidate only, no physical print qualification. Earlier 4mm diagnostic failed font and remains unchanged.',source_sha256=source,
  shared_helper_sha256=digest(A.helper/'part_label.py'),badge_width_mm=width,badge_height_mm=height,badge_thickness_mm=2.65,remaining_land_mm=2.65-spec.depth_mm,
  complete_original_domain_directional_mm3=diff,original_material_removed_mm3=vol(old.cut(q)),original_bounds=bbox(old),candidate_bounds=bbox(q),
  added_badge_prelabel_guard_overlap_mm3=pre,added_badge_postlabel_guard_overlap_mm3=post,clearance_basis='native receiver expansion per side 0.25mm; assembled seam nominal 0.10mm separate',
  printed_face='top of integral outboard badge, source +Z',catalog_release=False)
print('NATIVE LABEL GUARDS PASS',r['printed_lines'],width,height,diff,post,flush=True)
A.out.parent.mkdir(parents=True,exist_ok=True)
# Initial durable actual CAD/STL files before optional final roundtrip check.
A.out.mkdir(exist_ok=False)
cq.exporters.export(q,str(A.out/'TMK-9005-R01-tracked-candidate.step'));q.exportStl(str(A.out/'TMK-9005-R01-tracked-candidate.stl'),.015,.08,relative=False)
sys.path.insert(0,str(A.repo.resolve()/'cad/v22/dec26-common-m4-station-dfm'));from raw_audit import raw
r['direct_raw']=raw(A.out/'TMK-9005-R01-tracked-candidate.stl');assert r['direct_raw']['pass']
r['native_file_sha256']={n:digest(A.out/n)for n in ('TMK-9005-R01-tracked-candidate.step','TMK-9005-R01-tracked-candidate.stl')}
(A.out/'audit.json').write_text(json.dumps(r,indent=2));print('ACTUAL DIRECT RAW PASS',r['direct_raw'],flush=True)
