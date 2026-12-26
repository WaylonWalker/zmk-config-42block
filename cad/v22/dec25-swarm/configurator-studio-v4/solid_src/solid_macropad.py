"""Solid Porta John-style macropad: editable stock minus native full key tools.
No shell, floor plate, or imported original CAD. v2 lower tool experimental.
"""
from dataclasses import dataclass,asdict
from pathlib import Path
import argparse,json,math
import cadquery as cq
from generate import params,full_tool,mesh_audit
V=cq.Vector
@dataclass(frozen=True)
class Design:
    columns:int=3
    rows:int=1
    pitch:float=19.05
    side_margin:float=16
    front_margin:float=22
    rear_margin:float=18
    height:float=23
    bottom_z:float=0
    corner_radius:float=4
    top_chamfer:float=3
    allowance:float=0
    wire_groove_width:float=3.2
    wire_groove_depth:float=1.9
    wire_y:float=10.28
    route:bool=True
def valid(s,name):
    assert len(s.Solids())==1 and s.isValid(),(name,len(s.Solids()))
    return s
def make_stock(p):
    assert p.columns>=1 and p.rows>=1
    w=(p.columns-1)*p.pitch+2*p.side_margin
    d=(p.rows-1)*p.pitch+p.front_margin+p.rear_margin
    x0=-w/2; y0=-(p.rows-1)*p.pitch/2-p.front_margin
    yc=y0+d/2
    f=cq.Sketch().rect(w,d).vertices().fillet(p.corner_radius)._faces.Faces()[0]
    wire=f.outerWire().translate((0,yc,p.bottom_z))
    s=valid(cq.Solid.extrudeLinear(wire,[],V(0,0,p.height-p.bottom_z)),'native rounded stock')
    top=[e for e in s.Edges() if abs(e.BoundingBox().zmin-p.height)<1e-6 and abs(e.BoundingBox().zmax-p.height)<1e-6]
    s=valid(s.chamfer(p.top_chamfer,None,top),'top perimeter chamfer')
    return s, dict(width=w,depth=d,height=p.height-p.bottom_z,xmin=x0,ymin=y0)
def regular_keys(p):
    return [dict(x=(i-(p.columns-1)/2)*p.pitch,y=(j-(p.rows-1)/2)*p.pitch,z=0,rotation=0,mirror_x=False) for j in range(p.rows) for i in range(p.columns)]
def transformed(tool,k):
    if k.get('mirror_x',False):tool=tool.mirror('YZ')
    return tool.rotate((0,0,0),(0,0,1),k.get('rotation',0)).translate((k['x'],k['y'],k.get('z',0)))
def build(p,keys=None):
    assert p.bottom_z==0 and p.height>10.1 and p.height<=28.35 and 0<=p.allowance<=.30
    s,bb=make_stock(p)
    stock=s
    uncut=s.Volume()
    keys=regular_keys(p) if keys is None else keys
    cutter=full_tool(params(p.allowance))
    cuts=[]
    for i,k in enumerate(keys):
        tool=transformed(cutter,k)
        v=s.Volume()
        s=valid(s.cut(tool).clean(),f'cut key {i+1}')
        removed=v-s.Volume()
        assert removed>0,('no cut',i)
        cuts.append(dict(key=i+1,**k,removed_mm3=removed,remaining_mm3=s.Volume()))
        print(cuts[-1],flush=True)
    native=s
    routes=[]
    if p.route:
        # Open underside surface grooves (not enclosed bridges) connect each row's
        # native curved wire exits and terminate at the right side. No claim that
        # this is original routing or a complete matrix. One shared raceway per row.
        assert keys==regular_keys(p),'default grooves only for regular unrotated grid; use --no-route for custom layouts'
        for row in range(p.rows):
            y=(row-(p.rows-1)/2)*p.pitch+p.wire_y
            first=keys[row*p.columns]['x']
            x0=first-p.wire_groove_width/2
            x1=bb['width']/2+.5
            # Native pentagonal roof: both overhang walls rise at 45 degrees.
            # Start opening vertically, then rise to a pointed roof. No flat bridge.
            half=p.wire_groove_width/2; shoulder=p.bottom_z+p.wire_groove_depth-half
            assert shoulder>p.bottom_z
            profile=[V(x0,y-half,p.bottom_z-.05),V(x0,y+half,p.bottom_z-.05),
                     V(x0,y+half,shoulder),V(x0,y,p.bottom_z+p.wire_groove_depth),
                     V(x0,y-half,shoulder)]
            wire=cq.Wire.makePolygon(profile,close=True)
            groove=cq.Solid.extrudeLinear(wire,[],V(x1-x0,0,0))
            v=s.Volume()
            s=valid(s.cut(groove).clean(),f'row {row+1} wire exit groove')
            routes.append(dict(row=row+1,x_start=x0,x_end=x1,y=y,zmin=p.bottom_z,zmax=p.wire_groove_depth,removed_mm3=v-s.Volume(),nominal_section_width=p.wire_groove_width,nominal_depth=p.wire_groove_depth,roof_slope_degrees_from_horizontal=45))
            # Clearance guard: test complete swept groove volume remains void.
            assert s.intersect(groove).Volume()<1e-5
    report=dict(status='EXPERIMENTAL FULL NATIVE CUT INTO SOLID STOCK; PHYSICAL FIT NOT VERIFIED',parameters=asdict(p),dimensions=bb,stock_volume_mm3=uncut,after_key_cuts_volume_mm3=native.Volume(),final_volume_mm3=s.Volume(),remaining_stock_percent=100*s.Volume()/uncut,keys=cuts,routes=routes,native_tool_volume_mm3=cutter.Volume(),native_tool='v22 v2 lower socket provisional, exact scoped upper',valid=s.isValid(),solids=len(s.Solids()))
    return s,stock,native,report
def section_area(s,z):
    sec=s.intersect(cq.Solid.makeBox(999,999,.01,V(-499,-499,z-.005)))
    return sec.Volume()/.01
def export(p,out,keys=None):
    s,stock,native,report=build(p,keys)
    out.mkdir(parents=True,exist_ok=True)
    step=out/'case.step'; stl=out/'case-PRINT.stl'
    cq.exporters.export(s,str(step))
    for t,a in [(.025,.1),(.03,.15),(.015,.08),(.04,.2)]:
        cq.exporters.export(s,str(stl),tolerance=t,angularTolerance=a)
        m=mesh_audit(stl); print('mesh',t,a,m,flush=True)
        if m['topology_pass']:break
    report['mesh']=m
    report['mesh_tessellation']={'linear':t,'angular':a}
    report['mesh_volume_relative_error']=abs(m['mesh_signed_volume_mm3']-s.Volume())/s.Volume()
    assert report['mesh_volume_relative_error']<.01 and m['topology_pass'],'mesh failed'
    rt=cq.importers.importStep(str(step)).val()
    assert rt.isValid() and len(rt.Solids())==1
    report['step_roundtrip_delta_mm3']=rt.Volume()-s.Volume()
    report['sections']=[dict(z=z,stock_area_mm2=section_area(stock,z),after_keys_area_mm2=section_area(native,z),after_grooves_area_mm2=section_area(s,z)) for z in [.25,1.,2.75,4.,7.6,8.1,9.,10.2,15.,22.]]
    (out/'validation.json').write_text(json.dumps(report,indent=2)+'\n')
    print('DONE',out,flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--out',type=Path,default=Path('out'));a.add_argument('--columns',type=int,default=3);a.add_argument('--rows',type=int,default=1);a.add_argument('--allowance',type=float,default=0);a.add_argument('--no-route',action='store_true');a.add_argument('--layout',type=Path);args=a.parse_args()
    p=Design(columns=args.columns,rows=args.rows,allowance=args.allowance,route=not args.no_route)
    export(p,args.out,json.loads(args.layout.read_text()) if args.layout else None)
