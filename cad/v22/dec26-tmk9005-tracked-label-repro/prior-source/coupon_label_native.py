"""Isolated CAD label-land review, same immutable functional coupon geometry.
One provisional native V3 center proof; production shared helper is separate.
No original coupon export overwritten. Part catalog IDs allocated by owner/root.
"""
from pathlib import Path
import argparse,sys,json,hashlib
import cadquery as cq
from cadquery import Vector as V
FONT=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
def vol(q):return sum(s.Volume(1e-8)for s in q.Solids())
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def ov(a,b):return vol(a.intersect(b))
def valid(q):assert q.isValid() and len(q.Solids())==1;return q
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def bbox(q):
 b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def make_text(text,size,origin,depth):
 return cq.Compound.makeText(text,size,depth,font='DejaVu Sans',fontPath=str(FONT),kind='bold',halign='center',valign='center',position=cq.Plane(origin=origin,xDir=(1,0,0),normal=(0,0,1)))
def mark_badge(original,direction,lines,guards,fit_value,fit_basis,side,source_digest):
 """Bed-supported thin side badge. Never put glyphs in functional original
 domain. Engraved cavity is .5 deep, badge 2.65 thick (2.15 remaining)."""
 B=original.BoundingBox();base=round(B.zmin,6);z=base+2.65;depth=.5
 # Measure *native* glyph height from pinned font. Cap target4.0.
 target=4.0;H=make_text('H',5.5,(0,0,0),.1).BoundingBox().ylen
 size=5.5*target/H;T=[make_text(s,size,(0,0,0),.1)for s in lines]
 dims=[(x.BoundingBox().xlen,x.BoundingBox().ylen)for x in T]
 width=float(__import__('math').ceil(max(x[0] for x in dims)+3.0))
 height=float(__import__('math').ceil(sum(x[1]for x in dims)+(len(lines)-1)*1.2+3.0))
 assert height<=B.ylen+.5,'native text cannot fit safe badge height; explicitly enlarge in review only'
 cy=(B.ymin+B.ymax)/2;edge=B.xmin if direction<0 else B.xmax
 # Pad rests on same print plane. 0.80 native overlap ensures one solid.
 # Label cut lies only outboard, ≥1.5 margin from all edges.
 if direction<0:x0,x1=edge-width,edge+.8;cx=edge-width/2;outer0,outer1=x0,edge
 else:x0,x1=edge-.8,edge+width;cx=edge+width/2;outer0,outer1=edge,x1
 pad=box(x0,x1,cy-height/2,cy+height/2,base,z)
 unlabeled=valid(original.fuse(pad).clean())
 original_domain=box(B.xmin,B.xmax,B.ymin,B.ymax,B.zmin,B.zmax)
 added=unlabeled.cut(original).clean();assert added.isValid()
 assert vol(original.cut(unlabeled))<1e-7 and ov(added,original_domain)<1e-7
 safe=box(outer0+1.,outer1-1.,cy-height/2+1.,cy+height/2-1.,z-depth-.001,z+.1)
 y=cy+sum(x[1]for x in dims)/2+(len(lines)-1)*1.2/2
 letters=[];bd=[]
 for s,(w,h)in zip(lines,dims):
  yy=y-h/2;y-=h+1.2
  t=make_text(s,size,(cx,yy,z-depth),depth+.05)
  # OCCT font valign center is based on font metrics; correct actual native
  # outline centroid/bounding box to the intended row midpoint.
  bb=t.BoundingBox();t=t.translate((cx-(bb.xmin+bb.xmax)/2,yy-(bb.ymin+bb.ymax)/2,0));assert t.isValid()
  assert vol(t.cut(safe))<1e-7,(s,bbox(t),bbox(safe))
  letters.extend(t.Solids());bd.append(dict(text=s,actual_native_bbox=bbox(t),actual_cap_height_mm=target))
 cut=cq.Compound.makeCompound(letters)
 assert max((ov(cut,g)for g in guards.values()),default=0)<1e-8
 marked=valid(unlabeled.cut(cut).clean());protected=marked.intersect(original_domain).clean()
 d1=vol(original.cut(protected));d2=vol(protected.cut(original));assert max(d1,d2)<1e-7,(d1,d2)
 new=marked.cut(original).clean();assert new.isValid()
 checks={n:ov(new,g)for n,g in guards.items()};assert max(checks.values(),default=0)<1e-8,checks
 r=dict(scope='one provisional isolated V3 center geometry proof, shared configurable helper and physical font/strength pending. No old coupon or production geometry altered.',part_number=lines[0],label_rows=lines,fit_value_mm=fit_value,fit_basis=fit_basis,side=side,source_sha256=source_digest,font_file=FONT.name,font_sha256=digest(FONT),nominal_font_size_mm=size,actual_native_cap_height_mm=target,actual_glyph_boxes=bd,badge_width_mm=width,badge_height_mm=height,badge_thickness_mm=2.65,engrave_depth_mm=depth,badge_remaining_wall_mm=2.65-depth,orientation='source Z-up, text native +X from print top',original_domain_directional_mm3=[d1,d2],original_material_removed_mm3=vol(original.cut(marked)),new_material_guard_overlap_mm3=checks,actual_native_engraved_material_mm3=vol(unlabeled.cut(marked)),original_bounds=bbox(original),new_bounds=bbox(marked),valid=marked.isValid(),solid_count=len(marked.Solids()))
 return marked,r
def v3_center(repodir):
 pth=repodir/'cad/v22/dec26-determinate-alignment-coupon';sys.path.insert(0,str(pth))
 from determinate import P,parts,hardware,box as b
 p=P();a0,b0=parts(p);h,sh,pi,g,bg,s,drv,heater=hardware(p);a=valid(a0.cut(h,sh).clean());side=valid(b0.cut(pi).clean())
 # Actual immutable V3 source witness cuts copied from verify_v3.py;
 # independent successor only; never import script whose main loop writes files.
 a=valid(a.cut(b(-2.45,-2.05,-8.9,-7.8,p.h-.32,p.h+.1),b(-2.2,-1.8,-9.1,-8.72,18,20),b(-2.45,-2.05,7.8,8.9,-.1,.27)).clean())
 side=valid(side.cut(b(2.05,2.45,-8.9,-7.8,p.h-.32,p.h+.1),b(1.8,2.2,-9.1,-8.72,18,20),b(2.05,2.45,7.8,8.9,-.1,.27)).clean())
 guards={'source_mate':side,'screw_access':h,'shaft':sh,'insert_pilot_roof':pi,'insert_wall':g,'head_bearing':bg,'screw':s,'driver':drv,'heater':heater}
 return a,guards,{n:digest(pth/n)for n in ('determinate.py','verify_v3.py','datum_audit.py')}
def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 old,guards,source=v3_center(a.repo.resolve())
 # First catalog-controlled marked revision, prior unmarked V3 historical.
 q,r=mark_badge(old,-1,['TMK-9005','R01 0.25 C'],guards,.25,'native receiver-tool expansion per side, mm; assembled seam nominal .10 separate','center',source)
 a.out.mkdir(exist_ok=True,parents=True);cq.exporters.export(q,str(a.out/'TMK-9005-R01.step'));q.exportStl(str(a.out/'TMK-9005-R01.stl'),.015,.08,relative=False)
 # Existing strict raw source audit from common station (no mesh repair).
 sys.path.insert(0,str(a.repo.resolve()/'cad/v22/dec26-common-m4-station-dfm'));from raw_audit import raw
 r['raw']=raw(a.out/'TMK-9005-R01.stl');assert r['raw']['pass']
 (a.out/'audit.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2),flush=True)
if __name__=='__main__':main()
