"""Full-MX 5x3 photo-inspired solid macro pad. All dimensions estimates.
Actual 15 native V9a negatives, source-exact .05 management marker.
No original CAD or photo geometry import. Controller reserve is NOT a measured
component. User photos are private visual reference only.
"""
from dataclasses import dataclass,asdict
from pathlib import Path
import json,math,argparse
import cadquery as cq
from assemble_negative_v9 import build as mx
from serial_ops import cut,intersect,fuse
V=cq.Vector
@dataclass(frozen=True)
class Pad:
    cols:int=5
    rows:int=3
    pitch:float=19.
    width:float=116.
    front:float=-55.
    back:float=50.
    height:float=23.
    row_center_y:float=11.
    corner_radius:float=6.
    top_chamfer:float=1.2
    well_margin:float=1.
    well_radius:float=3.
    well_floor:float=10.1
    cover_thickness:float=6.
    screw_x:float=52.
    screw_front_y:float=-47.
    screw_back_y:float=43.
    screw_shaft_r:float=2.25
    screw_head_r:float=3.85
    screw_head_depth:float=4.2
    insert_pilot_r:float=2.8
    insert_depth:float=7.
    insert_guard_r:float=3.95
    pocket_x:float=-20.
    pocket_y:float=-38.5
    pocket_width:float=42.
    pocket_depth:float=22.
    pocket_vertical:float=5.
    pocket_roof:float=10.6
    door_gap:float=.25
    door_radius:float=3.
    door_x:float=-20.
    door_y:float=-38.5
    door_width:float=44.
    door_depth:float=24.
    door_tab_x:float=7.
    door_tab_radius:float=5.5
    usb_x:float=-28.
    usb_width:float=12.
    usb_height:float=5.
    usb_z:float=3.
    reset_x:float=36.
    reset_y:float=-38.
    reset_radius:float=3.5
    reset_depth:float=4.
    groove_width:float=3.2
    groove_depth:float=1.9
    groove_end_margin:float=3.
def valid(a,label):
 assert a.isValid() and len(a.Solids())==1,(label,a.isValid(),len(a.Solids()))
 return a
def rounded(w,d,r,z,h,x=0,y=0):
    wire=cq.Sketch().rect(w,d).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((x,y,z))
    return cq.Solid.extrudeLinear(wire,[],V(0,0,h))
def cylinder(r,h,x,y,z):return cq.Solid.makeCylinder(r,h,V(x,y,z))
def taper_pocket(p):
    # Lower rounded rectangle; above it native ruled shrinking profiles
    # preserve <=45deg horizontal growth for pocket roof. End slot
    # .8mm width leaves short bridge, not full flat broad electronics roof.
    bottom=rounded(p.pocket_width,p.pocket_depth,2, -.1,p.pocket_vertical+.1,p.pocket_x,p.pocket_y)
    def wire(w,d,r,z):
      return cq.Sketch().rect(w,d).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((p.pocket_x,p.pocket_y,z))
    end_w=p.pocket_width-2*p.pocket_roof;end_d=p.pocket_depth-2*p.pocket_roof
    assert end_w>2 and end_d>.2
    top=cq.Solid.makeLoft([wire(p.pocket_width,p.pocket_depth,2,p.pocket_vertical),wire(end_w,end_d,min(.3,end_d/3),p.pocket_vertical+p.pocket_roof)],ruled=True)
    return valid(fuse(bottom,top).clean(),'support-oriented electronics reserve')
def roof_prism(x0,x1,y,z0,w,h):
    # underside-open 45° peaked raceway; 0.3mm vertical sides to make 1.9 height
    half=w/2;rise=h-half
    pts=[V(x0,y-half,z0-.1),V(x0,y+half,z0-.1),V(x0,y+half,z0+rise),V(x0,y,z0+h),V(x0,y-half,z0+rise)]
    return cq.Solid.extrudeLinear(cq.Wire.makePolygon(pts,close=True),[],V(x1-x0,0,0))
def usb_tool(p):
    # Width/height are intentionally clearance placeholders for unknown board.
    # Peaked upper roof avoids long horizontal bridge at front face.
    w=p.usb_width;h=p.usb_height;cz=p.usb_z
    x=p.usb_x;y=p.front-.5
    pts=[V(x-w/2,y,cz-h/2),V(x+w/2,y,cz-h/2),V(x+w/2,y,cz+h/2-1),V(x+w/2-1,y,cz+h/2),V(x-w/2+1,y,cz+h/2),V(x-w/2,y,cz+h/2-1)]
    return cq.Solid.extrudeLinear(cq.Wire.makePolygon(pts,close=True),[],V(0,p.pocket_y-p.pocket_depth/2-p.front+3,0))
def door_shape(p,widen=0.,z=-6.,h=6.):
    a=rounded(p.door_width+2*widen,p.door_depth+2*widen,p.door_radius+widen,z,h,p.door_x,p.door_y)
    # A separate rounded lobe on right for same M4 SHCS access.
    b=cylinder(p.door_tab_radius+widen,h,p.door_tab_x,p.door_y,z)
    c=cq.Solid.makeBox(p.door_tab_x-(p.door_x+p.door_width/2)+1+widen,2*(p.door_tab_radius+widen),h,V(p.door_x+p.door_width/2-1,p.door_y-p.door_tab_radius-widen,z))
    return valid(fuse(a,b,c).clean(),'door outline')
def main(p=Pad(),out=Path('out'),upper_only=False):
    out.mkdir(exist_ok=True,parents=True)
    center_y=(p.front+p.back)/2
    blank=rounded(p.width,p.back-p.front,p.corner_radius,0,p.height,0,center_y)
    top_edges=[e for e in blank.Edges() if abs(e.BoundingBox().zmin-p.height)<1e-7 and abs(e.BoundingBox().zmax-p.height)<1e-7]
    blank=valid(blank.chamfer(p.top_chamfer,None,top_edges),'outer subtle chamfer')
    stock_volume=blank.Volume()
    key_positions=[((i-(p.cols-1)/2)*p.pitch,p.row_center_y+(j-(p.rows-1)/2)*p.pitch) for j in range(p.rows) for i in range(p.cols)]
    well_w=(p.cols-1)*p.pitch+20+2*p.well_margin;well_d=(p.rows-1)*p.pitch+20+2*p.well_margin
    well=rounded(well_w,well_d,p.well_radius,p.well_floor,p.height-p.well_floor+1,0,p.row_center_y)
    body=valid(cut(blank,well),'single rounded recessed well')
    # Cap wells full-width native; lower cutter starts from source z range.
    if upper_only:
      from seat_upper import build as upper
      tool=upper()
    else:tool=mx(marker_diameter=.05)
    tools=[];rows=[]
    for i,(x,y) in enumerate(key_positions):
        t=tool.translate((x,y,0));tools.append(t)
        bef=body.Volume()
        body=valid(cut(body,t),f'key {i+1}')
        rows.append(dict(key=i+1,x=x,y=y,removed_mm3=bef-body.Volume(),valid=True,solids=1))
        print('key',rows[-1],flush=True)
        assert rows[-1]['removed_mm3']>0
    # Preserve pre-route stock for material checks. No electrical continuity claim.
    routes=[]
    if not upper_only:
      for j in range(p.rows):
        yy=p.row_center_y+(j-(p.rows-1)/2)*p.pitch+10.28
        x0=key_positions[0][0]-p.groove_end_margin;x1=-x0
        t=roof_prism(x0,x1,yy,0,p.groove_width,p.groove_depth);bef=body.Volume()
        body=valid(cut(body,t),f'local row groove {j+1}');routes.append(dict(y=yy,removed_mm3=bef-body.Volume(),shape='new local open peaked wire route, not complete net routing'))
    # Actual controller opening/cover placeholder, not known hardware.
    cavity=taper_pocket(p);usb=usb_tool(p)
    # Door screw tab lives on right of pocket. It must not collide cavity.
    mounts=[(sx*p.screw_x,y) for sx in [-1,1] for y in [p.screw_front_y,p.screw_back_y]]+[(p.door_tab_x,p.door_y)]
    guard_results=[]
    for i,(x,y) in enumerate(mounts):
       guard=cylinder(p.insert_guard_r,p.insert_depth,x,y,0)
       # Actual material prior bore, measure lost support against pocket/USB.
       o=cut(guard,body).Volume();pc=intersect(guard,cavity).Volume();uc=intersect(guard,usb).Volume()
       guard_results.append(dict(mount=i+1,xy=[x,y],outside_native_material_mm3=o,pocket_overlap_mm3=pc,usb_overlap_mm3=uc))
    print('mount guards',guard_results,flush=True)
    pocket_impacts=[intersect(cavity,t).Volume() for t in tools];usb_impacts=[intersect(usb,t).Volume() for t in tools]
    print('pocket/key overlaps',pocket_impacts,'USB/key overlaps',usb_impacts,flush=True)
    body=valid(cut(body,cavity),'underside support-oriented electronics reserve')
    body=valid(cut(body,usb),'front USB-C placeholder access')
    # Reset access open underside; placeholder sized until actual switch known.
    reset=cylinder(p.reset_radius,p.reset_depth+.1,p.reset_x,p.reset_y,-.1)
    body=valid(cut(body,reset),'recessed underside button placeholder')
    for i,(x,y) in enumerate(mounts):
       # Blind pilot with conical end: 45deg roof instead of flat unsupported roof.
       cyl=cylinder(p.insert_pilot_r,p.insert_depth,x,y,-.05)
       cone=cq.Solid.makeCone(p.insert_pilot_r,.05,p.insert_pilot_r-.05,V(x,y,p.insert_depth-.05))
       body=valid(cut(body,fuse(cyl,cone).clean()),f'M4 pilot {i+1}')
    # Full bottom cover is only a thin external plate over local negative cuts;
    # no hollow case interior. Separate single screw door in plate.
    cover=rounded(p.width,p.back-p.front,p.corner_radius,-p.cover_thickness,p.cover_thickness,0,center_y)
    door=door_shape(p,z=-p.cover_thickness,h=p.cover_thickness)
    opening=door_shape(p,p.door_gap,z=-p.cover_thickness-.1,h=p.cover_thickness+.2)
    cover=valid(cut(cover,opening),'separate access door opening')
    for i,(x,y) in enumerate(mounts):
       target=door if i==4 else cover
       hole=cylinder(p.screw_shaft_r,p.cover_thickness+.2,x,y,-p.cover_thickness-.1)
       head=cylinder(p.screw_head_r,p.screw_head_depth+.1,x,y,-p.cover_thickness-.1)
       target=valid(cut(target,hole,head),f'M4 SHCS cover recess {i+1}')
       if i==4:door=target
       else:cover=target
    cover=valid(cut(cover,cylinder(p.reset_radius,p.cover_thickness+.2,p.reset_x,p.reset_y,-p.cover_thickness-.1)),'button access cover')
    overlaps={'body_cover':intersect(body,cover).Volume(),'body_door':intersect(body,door).Volume(),'door_cover':intersect(door,cover).Volume()}
    print('part overlaps',overlaps,flush=True)
    assert all(x<1e-5 for x in overlaps.values())
    # Save actual model and parts. STEP uses assembly coordinates, printable
    # STLs put each part flat on its own Z=0 datum (no rotation).
    prefix='upper-preview' if upper_only else 'full'
    for name,a,shift in [('case',body,0),('cover',cover,p.cover_thickness),('door',door,p.cover_thickness)]:
       cq.exporters.export(a,str(out/f'{prefix}-{name}.step'))
       a.translate((0,0,shift)).exportStl(str(out/f'{prefix}-{name}-PRINT.stl'),.025,.1)
    cq.exporters.export(cq.Compound.makeCompound([body,cover,door]),str(out/f'{prefix}-assembly.step'))
    rep=dict(status='PHOTO-INSPIRED PARAMETRIC FULL MX MACRO PAD; DIMENSIONS ESTIMATED; HARDWARE RESERVE PLACEHOLDER, NO PHYSICAL FIT',upper_only=upper_only,params=asdict(p),well_mm=[well_w,well_d],key_cuts=rows,stock_volume_mm3=stock_volume,case_volume_mm3=body.Volume(),cover_volume_mm3=cover.Volume(),door_volume_mm3=door.Volume(),part_overlap_mm3=overlaps,mount_guards=guard_results,pocket_key_overlap_mm3=pocket_impacts,usb_key_overlap_mm3=usb_impacts,new_local_routes=routes,original_user_image='visual proportions only; no scale/measured CAD',limitations=['Actual USB/controller/door/battery hardware dimensions unconfirmed; pocket/USB/reset are replaceable candidate envelopes.','M4×8 example cap Ø7×4; cover recess head4.2mm, bearing ligament1.8mm. Confirm actual inserts and fit.','No complete wiring/diode/controller pin assignment; 3 local peaked raceways only.','Four case corner screws retain exterior cover, fifth same screw retains door; no hollow interior.'])
    (out/f'{prefix}-report.json').write_text(json.dumps(rep,indent=2));print('done',prefix,body.Volume(),flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--out',type=Path,default=Path('out'));a.add_argument('--upper-only',action='store_true');args=a.parse_args();main(out=args.out,upper_only=args.upper_only)
