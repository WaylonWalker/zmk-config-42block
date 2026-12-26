"""Native Porta John layout/stock/seam family, based on unchanged 42 source.
No original STEP/mesh geometry consumed by any generator.
New variants are design proposals, not proven complete keyboards.
"""
from dataclasses import dataclass,asdict,replace
from typing import Literal
from pathlib import Path
import math,json
import cadquery as cq
from layout_exact import Layout,build as exact42,rotate
from case_outer import Outer,build as outer_build,outline as stock_outline
from seam_native import Seam,wire as exact_seam_wire,tool as exact_seam_tool
from cap_well_round import Well,tool as exact_well
V=cq.Vector
@dataclass(frozen=True)
class Family:
    name:str
    rows:int
    columns:int
    stock_mode:Literal['original','narrow','rear_extension']
    removed_column:int|None=None
    outward_offset_mm:float=0.
PRESETS={
 'original42':Family('original42',3,6,'original'),
 'wide36':Family('wide36',3,5,'original',5,9.5),
 'narrow36':Family('narrow36',3,5,'narrow',5,-16.5),
 'extended54':Family('extended54',4,6,'rear_extension')
}
SPLIT_PRESETS={'split36':Family('split36',3,5,'narrow',5),'original42':PRESETS['original42'],'extended54':PRESETS['extended54']}
# Historical aliases are retained for proof-file compatibility only.
SPLIT_PROOF_ALIAS={'split36':'narrow36','original42':'original42','extended54':'extended54'}
ORDER=[2,3,1,0,5,4]
@dataclass(frozen=True)
class USBPort:
    side:Literal['left','right']
    edge:Literal['rear','front']
@dataclass(frozen=True)
class Electronics:
    mode:Literal['joined','split']='joined'
    usb_ports:tuple[USBPort,...]=(USBPort('right','rear'),)
    intent:Literal['single_controller','dual_controller','undetermined']='undetermined'
@dataclass(frozen=True)
class PointingIntent:
    device:Literal['none','tps43_touchpad','tps65_touchpad','trackpoint_ps2','pimoroni_trackball_i2c']='none'
    location:Literal['joined_center','split_inner_left','split_inner_right']='joined_center'
def validate_electronics(e):
    assert e.mode in ('joined','split')
    assert 1<=len(e.usb_ports)<=2,'one or two physical connector options'
    assert all(v.side in ('left','right') and v.edge in ('rear','front') for v in e.usb_ports)
    assert len({(v.side,v.edge) for v in e.usb_ports})==len(e.usb_ports),'duplicate connector on same panel'
    assert e.intent in ('single_controller','dual_controller','undetermined')
    return e
def resolve(name):
    return (PRESETS[name] if name in PRESETS else SPLIT_PRESETS[name]) if isinstance(name,str) else name
def build_layout(name='original42',p=Layout()):
    f=resolve(name); base=exact42(p)
    assert f.rows in (3,4) and f.columns in (5,6)
    assert (f.columns==5)==(f.removed_column is not None)
    if f.stock_mode=='narrow':
        assert f.removed_column==5,'narrow stock requires outermost col5 deletion, do not compress key pitch'
    if f.name=='original42' and f.rows==3 and f.columns==6:return base
    keys=[]
    if f.rows==4:
        stagger=[0,0,p.middle_stagger,p.ring_stagger,p.pinky_stagger,p.pinky_stagger]
        for col in ORDER:
            if col==f.removed_column:continue
            x,y=rotate(p.shoulder_gap/2+col*p.pitch,3*p.pitch+stagger[col],p.cluster_yaw)
            keys.append(dict(x=x,y=y,rotation=p.cluster_yaw,mirror_x=False))
    for i,k in enumerate(base[:18]):
        if ORDER[i%6]!=f.removed_column:keys.append(k)
    keys.extend(base[-3:])
    # User-requested wider shoulder posture: rigid world-X half-pitch shift
    # for wide36 only, preserving Y, yaw, pitch and thumb relative geometry.
    if f.outward_offset_mm:
        assert f.name in ('wide36','narrow36')
        keys=[dict(k,x=k['x']+f.outward_offset_mm) for k in keys]
    assert len(keys)==f.rows*f.columns+3
    return keys
def split_transform(x,y,rotation,name='original42',p=Layout()):
    # Undo the joined world X shoulder translation, then rigidly rotate the
    # entire hand around the original source frame origin. The standard
    # inner-column datum returns to (shoulder_gap/2,0) in local placement.
    f=resolve(name)
    a,b=rotate(x-f.outward_offset_mm,y,-p.cluster_yaw)
    return a,b,rotation-p.cluster_yaw

def build_split_layout(name='original42',p=Layout()):
    out=[]
    for k in build_layout(name,p):
        x,y,yaw=split_transform(k['x'],k['y'],k['rotation'],name,p)
        out.append(dict(k,x=x,y=y,rotation=yaw))
    return out

def split_native_transform(shape,name='original42',p=Layout()):
    f=resolve(name)
    return shape.translate((-f.outward_offset_mm,0,0)).rotate((0,0,0),(0,0,1),-p.cluster_yaw)

def locations(name='original42',p=Layout(),mode='joined'):
    f=resolve(name); keys=[]
    for row in range(f.rows-1,-1,-1):
        for col in ORDER:
            if col!=f.removed_column:keys.append(dict(row=row,col=col,profile='standard',source_id=f'r{row}c{col}'))
    keys += [dict(row=None,col=None,profile='saddle',source_id=f'thumb{j}') for j in (1,2,3)]
    return [{**k,**label,'hand':hand,'x':k['x']*(1 if hand=='right' else -1),
             'rotation':k['rotation']*(1 if hand=='right' else -1)}
            for hand in ('right','left') for k,label in zip(build_split_layout(f,p) if mode=='split' else build_layout(f,p),keys)]
def stock_parameters(name='original42',p=Layout(),base=Outer()):
    f=resolve(name)
    if f.stock_mode=='narrow':
        return replace(base,half_width=base.half_width-p.pitch+f.outward_offset_mm,wrist_center_x=base.wrist_center_x-p.pitch+f.outward_offset_mm)
    if f.stock_mode=='rear_extension':
        return replace(base,back_y=base.back_y+p.pitch*(f.rows-3))
    return base
def split_stock_parameters(name='original42',p=Layout(),base=Outer(),margin=None):
    from split_stock import stock_bounds,Split
    return stock_bounds(build_split_layout(name,p),base,p,margin or Split())

def build_stock(name='original42',p=Layout(),base=Outer()):
    return outer_build(stock_parameters(name,p,base))
def seam_path(name='original42',p=Layout()):
    f=resolve(name)
    w,es,g=exact_seam_wire()
    if f.rows==3:
        if not f.outward_offset_mm:return w,es,g
        es=[e.translate((f.outward_offset_mm,0,0)) for e in es]
        w=cq.Wire.assembleEdges(es);assert w.isValid()
        return w,es,g
    # Source segment 8 is parallel to original rotated finger-row line.
    # Extend its end by the exact row displacement, then translate the
    # connected rear segment group 9-15. This preserves source relative
    # radii, cap-gap geometry and seam bends. No global seam scaling.
    dx,dy=rotate(0,p.pitch*(f.rows-3),p.cluster_yaw);delta=V(dx,dy,0)
    tangent=(es[8].endPoint()-es[8].startPoint()).normalized()
    assert tangent.cross(delta.normalized()).Length<1e-8
    es=[*es[:8],cq.Edge.makeLine(es[8].startPoint(),es[8].endPoint()+delta),*[e.translate(delta) for e in es[9:]]]
    g=[(a.endPoint()-b.startPoint()).Length for a,b in zip(es,es[1:])]
    assert max(g)<1e-6
    w=cq.Wire.assembleEdges(es);assert w.isValid() and len(w.Edges())==16
    return w,es,g
def build_seam(name='original42',p=Layout(),sp=Seam()):
    f=resolve(name)
    if f.rows==3 and not f.outward_offset_mm:return exact_seam_tool(sp)
    w,es,g=seam_path(f,p);s=es[0].startPoint();t=(es[0].endPoint()-s).normalized();n=V(-t.y,t.x,0)
    a=s-n*sp.gap/2;b=s+n*sp.gap/2;dz=V(0,0,sp.height/2)
    profile=cq.Wire.makePolygon([a-dz,b-dz,b+dz,a+dz],close=True)
    t=cq.Solid.sweep(profile,[],w,makeSolid=True,isFrenet=False)
    assert t.isValid() and len(t.Solids())==1
    return t
def build_rounded_well(name='original42',p=Layout(),wp=Well()):
    f=resolve(name)
    wp=replace(wp,cap_clearance=p.cap_clearance)
    return exact_well(wp, None if f.name=='original42' else build_layout(f,p),f.outward_offset_mm)
def build_split_rounded_well(name='original42',p=Layout(),wp=Well()):
    tool,report=build_rounded_well(name,p,wp)
    tool=split_native_transform(tool,name,p)
    assert tool.isValid()
    return tool,{**report,'placement':'rigid inverse cluster yaw and shoulder offset; source thumb/anti-spike/well geometry unchanged'}

def build_assembly_stock(name='original42',p=Layout(),base=Outer(),electronics=Electronics()):
    """Actual source-native stock output; hardware options are intent only."""
    e=validate_electronics(electronics)
    if e.mode=='joined':
        assert resolve(name).name!='split36','split36 is standalone-only'
        stock,stages=build_stock(name,p,base)
        seam=build_seam(name,p)
        v=stock.cut(seam,seam.mirror('YZ')).clean()
        solids=sorted(v.Solids(),key=lambda q:q.Center().x)
        assert v.isValid() and len(solids)==3 and all(q.isValid() for q in solids)
        return dict(zip(('left','center','right'),solids)),dict(mode='joined',native_stock_stages=stages,gear='three-part seam; USB/module intent not cut')
    from split_stock import build_right
    if resolve(name).name in ('wide36','narrow36'):name='split36'
    right,meta=build_right(build_split_layout(name,p),split_stock_parameters(name,p,base),p)
    left=right.mirror('YZ')
    assert right.isValid() and left.isValid() and len(right.Solids())==len(left.Solids())==1
    return {'left':left,'right':right},dict(mode='split',native_closed_inside_edge=meta,gear='two independent closed stock halves; no center deletion or firmware claim')
def family_spec(name='original42',p=Layout(),base=Outer(),electronics=Electronics(),pointing=PointingIntent()):
    f=resolve(name);electronics=validate_electronics(electronics);assert electronics.mode=='split' or f.name!='split36','split36 is standalone-only'
    if electronics.mode=='split' and f.name in ('wide36','narrow36'):f=SPLIT_PRESETS['split36']
    o=split_stock_parameters(f,p,base) if electronics.mode=='split' else stock_parameters(f,p,base);keys=locations(f,p,mode=electronics.mode)
    x=2*o.half_width;y=o.back_y-(o.front_y-o.wrist_depth)
    from split_stock import inner_wall,Split,inner_path,rear_path,outline as standalone_outline
    x,near=inner_wall(build_split_layout(f,p) if electronics.mode=='split' else build_layout(f,p),p,Split())
    ports=[]
    for port in electronics.usb_ports:
        # Source holder convention local X=0 on exterior, local X<0 inward.
        # Final x and actual controller envelope require native collision proof.
        ports.append(dict(side=port.side,edge=port.edge,edge_label='top/rear key-row edge' if port.edge=='rear' else 'bottom/front palm-tip edge',
                          candidate_panel_y_mm=(None if electronics.mode=='split' and port.edge=='rear' else o.back_y if port.edge=='rear' else o.front_y-o.wrist_depth),
                          candidate_panel_path_mm=rear_path(build_split_layout(f,p),o,p) if electronics.mode=='split' and port.edge=='rear' else None,
                          holder_yaw_deg=(None if electronics.mode=='split' and port.edge=='rear' else 90 if port.edge=='rear' else -90),
                          final_x_mm=None,mechanical_cut_verified=False))
    assert pointing.device in ('none','tps43_touchpad','tps65_touchpad','trackpoint_ps2','pimoroni_trackball_i2c')
    assert pointing.location in ('joined_center','split_inner_left','split_inner_right')
    if pointing.device!='none':
        assert (electronics.mode=='joined')==(pointing.location=='joined_center'),'pointing module location must match assembly mode'
    pointing_proposal=dict(device=pointing.device,location=pointing.location,minimum_active_surface_mm=None,proposed_center_xy_mm=None,
        scope='intent only; actual module board, holder, cable/depth and battery/controller/wire clearance not established; no physical cuts',
        compatibility='interface names are proposals; pin voltage, driver, firmware and bus wiring unverified')
    if pointing.device in ('tps43_touchpad','tps65_touchpad'):
        w,h=(43,40) if pointing.device=='tps43_touchpad' else (65,49)
        pointing_proposal['minimum_active_surface_mm']=[w,h]
        if pointing.location=='joined_center':pointing_proposal['proposed_center_xy_mm']=[0,0]
        else:
            side=1 if pointing.location=='split_inner_right' else -1
            pointing_proposal['proposed_center_xy_mm']=[side*(x+4+w/2),o.front_y+1+h/2]
    split_proposal=dict(halves=2,right_inside_x_mm=x,left_inside_x_mm=-x,
                        negative_conservative_inner_extent_mm=near,nominal_inner_margin_mm=near-x,
                        right_outline_mm=standalone_outline(o,x,build_split_layout(f,p),p) if electronics.mode=='split' else None,inner_path_mm=inner_path(build_split_layout(f,p),o,p) if electronics.mode=='split' else None,rear_path_mm=rear_path(build_split_layout(f,p),o,p) if electronics.mode=='split' else None,half_width_mm=o.half_width-x,
                        internal_key_cluster_yaw_deg=0 if electronics.mode=='split' else p.cluster_yaw, local_coordinate_datum_mm=[p.shoulder_gap/2,0], adjustable_physical_spacing=electronics.mode=='split', edge_margin_mm=Split().edge_margin_mm if electronics.mode=='split' else None, method='key-envelope driven slim outline, shaped inner wall and native palm/perimeter features' if electronics.mode=='split' else 'separate joined stock')
    return dict(preset=asdict(f),layout_parameters=asdict(p),stock_parameters=asdict(o),key_count=len(keys),keys_per_hand=len(keys)//2,
                stock_width_mm=2*o.half_width,stock_depth_mm=y,nominal_outline_mm=stock_outline(o),keys=keys,
                assembly_mode=electronics.mode,split_contract=split_proposal,usb_port_intent=ports,electronic_intent=electronics.intent,pointing_module_intent=pointing_proposal,
                electronic_warning='Physical port count does not define controller topology; single master plus link vs independent dual controllers and power/firmware unverified.',
                variant_seam_rule='source path rear group translated +one row along native tangent' if f.rows==4 else ('original path rigid X shift alongside hand key cluster' if f.outward_offset_mm else 'original source seam path'),
                shoulder_posture_note='Standalone split: physical gap/angle user-adjustable; no baked-in yaw or shoulder translation' if electronics.mode=='split' else f'{f.outward_offset_mm:+g} mm rigid world-X shift per hand, mirrored left; unchanged pitch' if f.outward_offset_mm else 'original ergonomic shoulder pose',
                scope='layout, source stock, joined native seam proposal, standalone closed split outline, rounded cap wells, representative switch cuts; USB intent only, not complete wiring/hardware or physical fit',
                narrow_joined_status='preferred 289mm compact candidate; shared route/hardware guard proof separate; final rear M4/physical integration pending' if electronics.mode=='joined' and f.name=='narrow36' else None,
                unresolved='full repeated variant cut, selected M4 fastener and seam engagement check, routing and controller assignment, support-free physical print validation')
if __name__=='__main__':
    print(json.dumps({k:family_spec(k) for k in PRESETS},indent=2))
