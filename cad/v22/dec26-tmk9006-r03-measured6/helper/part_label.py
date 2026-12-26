"""Source-native parametric part-ID labels; caller supplies safe face and guards.
No automatic placement, mesh emboss, imported donor, or font fallback.
"""
from dataclasses import dataclass,asdict
from pathlib import Path
import hashlib,json,math,re,tempfile
from decimal import Decimal
import cadquery as cq
import numpy as np
from fontTools.ttLib import TTFont
from OCP.StdPrs import StdPrs_BRepFont,StdPrs_BRepTextBuilder
from OCP.NCollection import NCollection_Utf8String
from OCP.Graphic3d import Graphic3d_HTA_CENTER,Graphic3d_VTA_CENTER
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
from PIL import Image,ImageDraw
from scipy.ndimage import binary_opening,binary_fill_holes,distance_transform_edt,label
V=cq.Vector
GUARD_NAMES=('marker','seat','mate','fastener','wire','route')
IDENTITY=((1.,0.,0.,0.),(0.,1.,0.,0.),(0.,0.,1.,0.),(0.,0.,0.,1.))
TOL=1e-6

def check(ok,msg):
    if not ok:raise ValueError(msg)
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def volume(s):return sum(q.Volume(1e-8) for q in s.Solids())
def area(s):return sum(f.Area() for f in s.Faces())
def valid(s,what,single=False):
    check(s.isValid() and len(s.Solids())>0 and (not single or len(s.Solids())==1),f'{what}: invalid native solid')
    return s
@dataclass(frozen=True)
class LabelSpec:
    part_number:str
    revision:str
    origin:tuple
    normal:tuple
    x_dir:tuple
    print_transform:tuple
    font_family:str='DejaVu Sans'
    mode:str='engraved'
    size_mm:float=6.4
    depth_mm:float=.45
    stroke_mm:float=.80
    label_format:str='full'
    root_embed_mm:float=.10
    nozzle_mm:float=.40
    # Caller description is retained for catalog findability.
    surface_description:str=''
    tracking_mm:float=.80
    edge_land_mm:float=1.0
    revision_offset_y_mm:float|None=None
    fit_profile:str|None=None
    clearance_value:float|None=None
    clearance_unit:str|None=None
    fit_dimension:str|None=None
    print_calibration:bool=False
    calibration_size_mm:float|None=None
    calibration_offset_y_mm:float|None=None
    calibration_with_revision:bool=False
    side_mark:str|None=None
    side_mark_with_revision:bool=False
    nominal_reference:float|None=None
    signed_delta:float|None=None
    fit_display:str='absolute_explicit'
@dataclass(frozen=True)
class Guard:
    solid:object|None=None
    not_applicable_reason:str|None=None

def label_text(spec):
    check(re.fullmatch(r'TMK-[0-9]{4}',spec.part_number) is not None,'part number must be TMK-####')
    check(re.fullmatch(r'R[0-9]{2}',spec.revision) is not None and spec.revision!='R00','revision must be R01..R99')
    check(spec.label_format in ('full','compact','stacked'),'explicit full/compact/stacked label format')
    if spec.label_format=='stacked':return spec.part_number+'\n'+spec.revision
    return (spec.part_number if spec.label_format=='full' else spec.part_number[4:])+' '+spec.revision
def normalized_vectors(spec):
    n=np.array(spec.normal,float);x=np.array(spec.x_dir,float);o=np.array(spec.origin,float)
    check(n.shape==x.shape==o.shape==(3,) and np.isfinite([*n,*x,*o]).all(),'invalid plane vectors')
    check(abs(np.linalg.norm(n)-1)<1e-7 and abs(np.linalg.norm(x)-1)<1e-7 and abs(n@x)<1e-7,'normal and baseline must be orthonormal unit vectors')
    p=np.array(spec.print_transform,float)
    check(p.shape==(4,4) and np.isfinite(p).all() and np.max(abs(p[3]-[0,0,0,1]))<1e-8,'invalid print transform')
    R=p[:3,:3];check(np.max(abs(R.T@R-np.eye(3)))<1e-7 and abs(np.linalg.det(R)-1)<1e-7,'print transform must be proper rigid rotation+translation')
    pn=R@n;px=R@x
    check(pn[2]>=.70,'label must be on upward-facing known print surface; choose a different placement/orientation')
    check(abs(px[2])<=.72,'print baseline too steep')
    return o,n,x,p,pn,px
def validate_spec(spec):
    text=label_text(spec);check(isinstance(spec.surface_description,str) and spec.surface_description.strip(),'caller must describe label location')
    check(spec.mode in ('engraved','embossed'),'explicit engraved or embossed mode required')
    for name,lo,hi in [('size_mm',3.2,12),('depth_mm',.30,.9),('stroke_mm',.35,1.2),('root_embed_mm',.05,.3),('nozzle_mm',.20,.6),('tracking_mm',.35,2),('edge_land_mm',.5,3)]:
        v=getattr(spec,name);check(type(v) in(int,float) and math.isfinite(v) and lo<=v<=hi,f'{name} outside supported range')
    check(spec.stroke_mm>=1.25*spec.nozzle_mm and spec.tracking_mm>=spec.stroke_mm,'stroke and tracking must meet nozzle screen')
    check(spec.nozzle_mm<.39 or (spec.stroke_mm>=.8 and spec.edge_land_mm>=1.),'standard .4 nozzle requires >=.8 stroke/gap and >=1mm edge land')
    if spec.label_format=='stacked':check(type(spec.revision_offset_y_mm) in(int,float) and math.isfinite(spec.revision_offset_y_mm),'stacked revision requires explicit y offset')
    else:check(spec.revision_offset_y_mm is None,'revision offset only for stacked format')
    fit=[spec.fit_profile,spec.clearance_value,spec.clearance_unit,spec.fit_dimension]
    if any(x is not None for x in fit):
        check(spec.fit_profile in ('tight','standard','loose') and type(spec.clearance_value) in(int,float) and math.isfinite(spec.clearance_value) and spec.clearance_unit=='mm' and isinstance(spec.fit_dimension,str) and re.fullmatch('[A-Z][A-Z0-9]{0,11}',spec.fit_dimension),'fit metadata requires exact profile, signed dimension/value in mm; no inferred clearance')
    check(spec.side_mark is None or spec.side_mark in ('L','R','C','S'),'side mark must be explicit L/R/C/S')
    check(type(spec.side_mark_with_revision) is bool and (not spec.side_mark_with_revision or (spec.side_mark and spec.label_format=='stacked')),'revision-line side mark requires stacked label and explicit side marker')
    check(spec.fit_display in ('absolute_explicit','nominal_offset'),'unknown fit display format')
    if spec.nominal_reference is not None or spec.signed_delta is not None or spec.fit_display=='nominal_offset':
        check(all(x is not None for x in fit) and type(spec.nominal_reference) in(int,float) and type(spec.signed_delta) in(int,float) and math.isfinite(spec.nominal_reference) and math.isfinite(spec.signed_delta),'nominal/delta metadata requires actual nominal, signed delta and fit values')
        check(abs(spec.nominal_reference+spec.signed_delta-spec.clearance_value)<1e-9,'actual clearance must equal nominal reference plus signed delta')
        check((spec.fit_profile=='standard' and abs(spec.signed_delta)<1e-9) or (spec.fit_profile=='tight' and spec.signed_delta<0) or (spec.fit_profile=='loose' and spec.signed_delta>0),'fit profile must match nominal signed-offset direction')
    
    check(type(spec.calibration_with_revision) is bool,'calibration_with_revision must be boolean')
    if spec.print_calibration:
        check(all(x is not None for x in fit),'printed calibration requires actual fit metadata')
        if spec.calibration_with_revision:
            check(spec.label_format=='stacked' and spec.calibration_offset_y_mm is None and spec.calibration_size_mm is None,'revision-line calibration uses revision line actual size and offset')
        else:
            check(type(spec.calibration_size_mm) in(int,float) and 3.2<=spec.calibration_size_mm<=12 and type(spec.calibration_offset_y_mm) in(int,float) and math.isfinite(spec.calibration_offset_y_mm),'explicit calibration line size and y offset required')
    else:check(spec.calibration_size_mm is None and spec.calibration_offset_y_mm is None and not spec.calibration_with_revision,'calibration placement supplied but not enabled')
    return text,normalized_vectors(spec)
def font_record(path,family,text,original_path=None,normalization_manifest=None):
    p=Path(path).resolve();check(p.is_file() and p.suffix.lower()=='.ttf','explicit static TrueType .ttf required')
    with TTFont(p) as f:
        check(f.flavor is None and 'glyf'in f and 'fvar'not in f and not any(k in f for k in ('COLR','CBDT','sbix','SVG ')),'unsupported font outlines')
        names={n.toUnicode().strip()for n in f['name'].names if n.nameID in (1,16)};check(family in names,'font family mismatch')
        cmap=f.getBestCmap();check(all(ord(c)in cmap and cmap[ord(c)]!='.notdef' for c in text),'explicit font missing required label glyphs')
        glyphs=[cmap[ord(c)] for c in text]
    record=dict(family=family,basename=p.name,source_sha256=sha(p),glyph_names=glyphs,method='explicit OCP font file path, no automatic fallback')
    if original_path is not None or normalization_manifest is not None:
        check(original_path is not None and normalization_manifest is not None,'explicit original font and vector-normalization manifest must both be provided')
        original=font_record(original_path,family,text)
        manifest=json.loads(Path(normalization_manifest).read_text())
        check(manifest.get('source_font_sha256')==original['source_sha256'] and manifest.get('derived_font_sha256')==record['source_sha256'],'font normalization provenance hash mismatch')
        check(glyphs==original['glyph_names'] and set(glyphs)<=set(manifest.get('glyph_names',[])),'normalized glyph provenance/coverage mismatch')
        record.update(original_font_basename=original['basename'],original_font_sha256=original['source_sha256'],
                      derived_font_sha256=record['source_sha256'],normalization_manifest_sha256=sha(normalization_manifest),
                      normalization_method=manifest.get('method','explicit vector normalization'),method='explicit normalized OCP font file, original/derived hashes and cmap checked; no font substitution')
    return record
def flat_outline(font_path,size,text,tracking):
    # Explicit native glyph shapes. Deliberate engineering tracking ensures
    # a guaranteed minimum horizontal character bounding-box gap; no tiny
    # font kerning collisions caused by a narrow default pair.
    f=StdPrs_BRepFont();check(f.Init(NCollection_Utf8String(str(Path(font_path).resolve())),float(size),0),'explicit OCP font file unavailable')
    parts=[];cursor=0.
    for c in text:
        if c==' ':
            cursor+=max(tracking,1.2)
            continue
        q=cq.Shape.cast(StdPrs_BRepTextBuilder().Perform(f,NCollection_Utf8String(c),theHAlign=Graphic3d_HTA_CENTER,theVAlign=Graphic3d_VTA_CENTER))
        check(q.isValid() and len(q.Faces())>0,'invalid native glyph outline; choose another explicit font')
        b=q.BoundingBox();parts.append(q.translate((cursor-b.xmin,0,0)))
        cursor+=b.xlen+tracking
    check(parts,'empty label line')
    s=cq.Compound.makeCompound(parts);check(s.isValid(),'invalid native text line')
    b=s.BoundingBox();return s.translate((-(b.xmin+b.xmax)/2,-(b.ymin+b.ymax)/2,0))

def fit_number(value,compact=False,signed=False):
    d=Decimal(str(value));text=format(d,'f')
    if '.'not in text:text+='.'
    before,after=text.split('.',1);after=after.rstrip('0').ljust(2,'0')
    text=before+'.'+after
    if compact:
        if text.startswith('0.'):text=text[1:]
        elif text.startswith('-0.'):text='-'+text[2:]
    if signed and d>=0:text='+'+text
    return text

def lines_for(spec,text):
    lines=[(t,spec.size_mm,0. if i==0 else float(spec.revision_offset_y_mm))for i,t in enumerate(text.split('\n'))]
    if spec.side_mark and not spec.side_mark_with_revision:
        t,size,y=lines[0];lines[0]=(t+' '+spec.side_mark,size,y)
    if spec.print_calibration:
        if spec.fit_display=='nominal_offset':
            delta='NOM' if abs(spec.signed_delta)<1e-9 else fit_number(spec.signed_delta,signed=True)
            fit=f'{delta} {fit_number(spec.clearance_value,compact=True)}'
        else:
            fit=f'{spec.fit_dimension} {spec.clearance_value:+g}{spec.clearance_unit}'
        if spec.calibration_with_revision:
            t,size,y=lines[1];lines[1]=(t+' '+fit,size,y)
        else:lines.append((fit,spec.calibration_size_mm,spec.calibration_offset_y_mm))
    if spec.side_mark_with_revision:
        t,size,y=lines[1];lines[1]=(t+' '+spec.side_mark,size,y)
    return lines

def line_shapes(font_path,spec,lines):
    parts=[];bboxes=[]
    for text,size,y in lines:
        s=flat_outline(font_path,size,text,spec.tracking_mm).translate((0,y,0));b=s.BoundingBox()
        if spec.nozzle_mm>=.39:check(b.ylen>=4.-1e-5,'actual capital/label height below4mm for .4 nozzle; use larger source font')
        for other in bboxes:check(max(b.ymin-other.ymax,other.ymin-b.ymax)>=spec.stroke_mm-1e-6,'line spacing is narrower than target stroke')
        parts.append(s);bboxes.append(b)
    return cq.Compound.makeCompound(parts)

def prism(outline,depth,z0):
    check(depth>0,'invalid text extrusion')
    p=cq.Shape.cast(BRepPrimAPI_MakePrism(outline.wrapped,V(0,0,depth).wrapped).Shape())
    return valid(p.translate((0,0,z0)),'actual native glyph extrusion')
def projected_screen(glyph,diameters,pixel=.02,strict=True):
    rows=[]
    for i,solid in enumerate(glyph.Solids()):
        verts,faces=solid.tessellate(.02,.12);v=np.array([tuple(x)[:2] for x in verts]);lo=v.min(0)-.5;hi=v.max(0)+.5
        w,h=np.ceil((hi-lo)/pixel).astype(int)+1
        check(w*h<10_000_000,'glyph projection exceeds bounded screen size')
        im=Image.new('1',(int(w),int(h)));d=ImageDraw.Draw(im)
        for face in faces:d.polygon([tuple(q)for q in (v[list(face)]-lo)/pixel],fill=1)
        mask=np.asarray(im)>0;before=int(label(mask)[1]);check(before>0,'empty projected glyph')
        gates=[]
        holes=binary_fill_holes(mask)&~mask;hole_labels,hole_count=label(holes)
        native_counter_count=sum(len(f.innerWires()) for f in solid.Faces() if f.geomType()=='PLANE' and f.normalAt().z>.99)
        # Pixel triangulation can leave one stray pixel hole at a curve
        # boundary. Count actual native top-face inner wires independently;
        # retain all native counters, and reject any extra raster holes
        # larger than four pixels, or missing native counters.
        raster_counters=sorted([(int((hole_labels==j).sum()),2*pixel*float(distance_transform_edt(hole_labels==j).max())) for j in range(1,hole_count+1)],reverse=True)
        actual=raster_counters[:native_counter_count];extras=raster_counters[native_counter_count:]
        counter_geometry_pass=hole_count>=native_counter_count and all(count<=4 for count,_ in extras)
        counter_diameters=[dia for _,dia in actual]
        for dia in diameters:
            radius=dia/2;n=int(math.ceil(radius/pixel));yy,xx=np.ogrid[-n:n+1,-n:n+1];disk=(xx*xx+yy*yy)*pixel*pixel<=radius*radius+1e-12
            m=binary_opening(mask,structure=disk);after=int(label(m)[1]);ret=100*int(m.sum())/int(mask.sum())
            gates.append(dict(diameter_mm=dia,before_components=before,after_components=after,retained_percent=ret,native_counter_count=native_counter_count,raster_hole_count=hole_count,raster_extra_holes_pixels=[count for count,_ in extras],counter_inscribed_diameters_mm=counter_diameters,pass_screen=before==after and ret>=65 and counter_geometry_pass and all(x+pixel>=dia for x in counter_diameters)))
        rows.append(dict(component=i,projected_area_mm2=float(mask.sum()*pixel*pixel),gates=gates))
    passed=bool(rows) and all(g['pass_screen'] for r in rows for g in r['gates'])
    if strict:check(passed,f'projected label stroke fails .4/target opening; increase size or choose explicit bold font: {[r for r in rows if not all(g["pass_screen"] for g in r["gates"])]}')
    return dict(pixel_mm=pixel,passed=passed,components=rows,scope='projected disk-opening connectivity and >=65% area retention, counter inscribed diameter; not exact minimum microscopic stroke or physical slicer certificate')

def validate_guards(guards):
    check(isinstance(guards,dict) and set(guards)==set(GUARD_NAMES),'guard witnesses must cover marker,seat,mate,fastener,wire,route explicitly')
    for name,g in guards.items():
        check(isinstance(g,Guard),'guard record must be Guard')
        if g.solid is None:check(isinstance(g.not_applicable_reason,str) and g.not_applicable_reason.strip(),f'{name}: witness or explicit not-applicable reason required')
        else:
            check(not g.not_applicable_reason,f'{name}: cannot both provide witness and waive it')
            valid(g.solid,f'{name} guard witness')
def directed_guard_difference(old,now):
    old_v=volume(old);now_v=volume(now)
    # Null or face-only shapes contain exactly zero material. Positive
    # material on either side is preserved in the strict directed audit.
    if old_v==0 or now_v==0:return [old_v,now_v]
    return [volume(old.cut(now)),volume(now.cut(old))]

def apply_label(part,spec,face,safe_region,guards,font_path,*,font_original_path=None,font_normalization_manifest=None):
    """Returns (labeled native solid, audit).
    face is a caller-selected original planar CQ Face; safe_region is a
    caller-authored volumetric witness enclosing the entire intended cutter
    including its overshoot. Guard solids must cover every functional feature.
    """
    valid(part,'original part',True);valid(safe_region,'explicit safe region');validate_guards(guards)
    text,(o,n,x,p,pn,px)=validate_spec(spec);lines=lines_for(spec,text);font=font_record(font_path,spec.font_family,' '.join(t for t,_,_ in lines),font_original_path,font_normalization_manifest)
    check(any(face.isSame(f) for f in part.Faces()) and face.geomType()=='PLANE','label face must be an original planar face of the part')
    f_normal=np.array(tuple(face.normalAt()),float)
    check(np.linalg.norm(f_normal-n)<1e-6,'label normal must match original outward face')
    check(abs((o-np.array(tuple(face.Center()),float))@n)<1e-5,'label origin not on nominated face plane')
    local=line_shapes(font_path,spec,lines)
    check(digest_matches(font_path,font),'font changed during glyph generation')
    plane=cq.Plane(origin=tuple(o),xDir=tuple(x),normal=tuple(n))
    projected=local.transformShape(plane.rG)
    footprint_area=area(projected)
    overlap_area=area(projected.intersect(face))
    check(abs(footprint_area-overlap_area)<TOL,'native glyph footprint escapes caller-selected face')
    lb=local.BoundingBox();land=spec.edge_land_mm
    rect=cq.Workplane('XY').center((lb.xmin+lb.xmax)/2,(lb.ymin+lb.ymax)/2).rect(lb.xlen+2*land,lb.ylen+2*land).wire().val()
    land_face=cq.Face.makeFromWires(rect).transformShape(plane.rG)
    land_area=area(land_face);land_common=area(land_face.intersect(face))
    check(abs(land_area-land_common)<TOL,'label rectangular edge-land witness escapes actual face')
    overshoot=.10
    z0=-spec.depth_mm if spec.mode=='engraved' else -spec.root_embed_mm
    height=spec.depth_mm+overshoot if spec.mode=='engraved' else spec.depth_mm+spec.root_embed_mm
    local_tool=prism(local,height,z0)
    screen=projected_screen(local_tool,[spec.nozzle_mm,spec.stroke_mm])
    tool=valid(local_tool.transformShape(plane.rG),'world-pose native glyph tool')
    check(volume(tool.cut(safe_region))<TOL,'native label tool escapes explicit safe region')
    expected_inside=volume(tool.intersect(part));ideal_inside=footprint_area*(-z0)
    check(abs(expected_inside-ideal_inside)<max(TOL,ideal_inside*1e-6),'label depth intersects an existing hole/edge or root lacks full contact')
    if spec.mode=='engraved':
        expected=tool.intersect(part);new=valid(part.cut(tool).clean(),'labeled engraved part',True)
        removed=part.cut(new);added=new.cut(part)
        directional=[volume(removed.cut(expected)),volume(expected.cut(removed))]
        check(volume(added)<TOL,'engraving unexpectedly added material')
        changed=removed
    else:
        expected=tool.cut(part);new=valid(part.fuse(tool).clean(),'labeled embossed part',True)
        removed=part.cut(new);added=new.cut(part)
        directional=[volume(added.cut(expected)),volume(expected.cut(added))]
        check(volume(removed)<TOL,'embossing unexpectedly removed material')
        changed=added
    check(volume(changed)>0 and max(directional)<TOL,'exact native labeled material differs from intended glyph change')
    check(volume(changed.cut(safe_region))<TOL,'actual change escapes safe region')
    witnesses={}
    for name,g in guards.items():
        if g.solid is None:witnesses[name]={'not_applicable_reason':g.not_applicable_reason}
        else:
            intersection=volume(changed.intersect(g.solid));check(intersection<TOL,f'label intersects protected {name} geometry')
            old=part.intersect(g.solid);now=new.intersect(g.solid)
            dif=directed_guard_difference(old,now)
            check(max(dif)<TOL,f'actual native protected {name} material changed')
            witnesses[name]={'changed_overlap_mm3':intersection,'directed_guard_material_difference_mm3':dif}
    b=local.BoundingBox()
    report=dict(status='native_label_material_pass',part_number=spec.part_number,revision=spec.revision,canonical_text=spec.part_number+' '+spec.revision,text=text,printed_lines=[t for t,_,_ in lines],
                placement=asdict(spec),print_normal=pn.tolist(),print_baseline=px.tolist(),font=font,
                native_glyph_width_mm=b.xlen,native_glyph_height_mm=b.ylen,projected_stroke=screen,
                footprint_area_mm2=footprint_area,face_overlap_area_mm2=overlap_area,edge_land_area_mm2=land_area,edge_land_common_mm2=land_common,ideal_contact_mm3=ideal_inside,actual_contact_mm3=expected_inside,
                removed_mm3=volume(removed),added_mm3=volume(added),directed_change_difference_mm3=directional,
                changed_outside_safe_region_mm3=volume(changed.cut(safe_region)),guards=witnesses,
                scope='native label geometry and local guard witness audit; no physical print, full triangle crossing or unprovided functional guard certification')
    return new,report

def digest_matches(path,record):return sha(path)==record['source_sha256']
def print_shape(part,transform):
    # Rigid BRep transform, never a post-export vertex edit.
    from OCP.gp import gp_Trsf
    from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
    a=np.array(transform,float);R=a[:3,:3]
    check(a.shape==(4,4) and np.isfinite(a).all() and np.max(abs(a[3]-[0,0,0,1]))<1e-8 and np.max(abs(R.T@R-np.eye(3)))<1e-7 and abs(np.linalg.det(R)-1)<1e-7,'invalid print rigid transform')
    t=gp_Trsf();t.SetValues(*a[:3,:].reshape(-1).tolist())
    q=valid(cq.Shape.cast(BRepBuilderAPI_Transform(part.wrapped,t,True).Shape()),'print-oriented native solid',True)
    check(abs(q.BoundingBox().zmin)<.05,'print transformation not bed-grounded; caller must specify real print pose')
    return q

def export_verified(part,original,report,out,validator):
    """Export untouched native and print-oriented STL; validate actual raw."""
    import sys
    sys.path.insert(0,str(Path(validator).resolve()))
    from raw_check import audit
    out=Path(out);out.mkdir(parents=True,exist_ok=False)
    step=out/'labeled-part.step';stl=out/'labeled-part.stl'
    cq.exporters.export(part,str(step));part.exportStl(str(stl),.025,.12,relative=False)
    reload=valid(cq.importers.importStep(str(step)).val(),'STEP-reloaded labeled part',True)
    diff=[volume(part.cut(reload)),volume(reload.cut(part))]
    check(max(diff)<TOL,'labeled STEP roundtrip changed native material')
    raw=audit(stl,1);check(raw['passed'] and raw['sha256']==sha(stl),'independent untouched raw gate failed')
    raw={**raw,'input':stl.name}
    transform=report['placement']['print_transform'];posed=print_shape(part,transform)
    files={'labeled-part.step':sha(step),'labeled-part.stl':sha(stl)}
    if np.max(abs(np.array(transform)-np.eye(4)))>1e-12:
        print_stl=out/'labeled-part-PRINT.stl';posed.exportStl(str(print_stl),.025,.12,relative=False)
        pr=audit(print_stl,1);check(pr['passed'] and pr['sha256']==sha(print_stl),'independent print-oriented raw gate failed')
        pr={**pr,'input':print_stl.name};files[print_stl.name]=sha(print_stl)
    else:print_stl=stl;pr=raw
    report={**report,'status':'native_verified','step_roundtrip_directed_difference_mm3':diff,'raw':raw,
            'print_stl':print_stl.name,'print_raw':pr,'print_zmin_mm':posed.BoundingBox().zmin,'files_sha256':files}
    (out/'label-audit.json').write_text(json.dumps(report,indent=2)+'\n')
    return report
