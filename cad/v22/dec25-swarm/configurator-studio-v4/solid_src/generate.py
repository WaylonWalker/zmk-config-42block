"""Native MX switch fit test coupons; generated from declared CAD dimensions.

No STEP or mesh is used as generator input. The full socket cutter remains
experimental, so its coupons are exploratory, not accepted replica geometry.
"""
from dataclasses import replace
from pathlib import Path
import json, argparse
import cadquery as cq
from seat_upper import Seat,build as upper
from pin_tools import Pins,build as pins
from socket_base import build as base
from socket_profile import build as socket
from wire_exit import build as wire
V=cq.Vector

def params(clearance):
    # This is total diameter/square-width allowance, not per side. Keep the
    # same tangent centers and 0.25mm radial taper across shoulder.
    return replace(Seat(),switch_width=14.5+clearance,switch_radius=.75+clearance/2,
                   clip_width=14+clearance,clip_radius=.5+clearance/2,
                   housing_width=16.5+clearance,housing_radius=.5+clearance/2)

def full_tool(p):
    outer,core=socket()
    parts=[outer,upper(p),*pins().values(),wire()]
    rail=cq.Workplane('XZ',origin=(0,10.79,0)).center(-9,4).ellipse(1,2).extrude(28.5).val()
    web=cq.Workplane('XY',origin=(0,0,2.05)).polyline([(-9.1,-1.71),(-7.3,.79),(-7.3,5.49),(-9.1,7.99)]).close().extrude(1.5).val()
    s=base()
    for part in [*parts,web,rail]:s=s.fuse(part).clean()
    bore=cq.Solid.makeCylinder(1.5,2.95+6.66,V(0,0,-6.66)).fuse(cq.Solid.makeCone(1.5,1.1,.4,V(0,0,2.95))).clean()
    s=s.cut(core,bore).clean()
    assert s.isValid() and len(s.Solids())==1
    return s

def coupon(kind,clearance,notches):
    p=params(clearance)
    if kind=='upper':
        z0=p.switch_bottom; x0=-13; y0=-13; h=26; w=26
        tool=upper(p)
    else:
        # Original lower housing opens on the underside. Keep rail at its
        # native shape and start above its flat base by only 0.01 mm to
        # avoid coplanar Boolean ambiguity.
        z0=-6.64; x0=-15; y0=-16; h=32; w=30
        tool=full_tool(p)
    top=p.cap_bottom
    blank=cq.Solid.makeBox(w,h,top-z0,V(x0,y0,z0))
    result=blank.cut(tool).clean()
    removed=blank.Volume()-result.Volume()
    assert removed>0 and result.isValid() and len(result.Solids())==1,(kind,clearance,len(result.Solids()))
    # Edge notches are generated features, not text. 1/2/3 identify each
    # clearance, independent of slicing, font or material. Notches lie
    # in the positive-Y rim well outside the switch opening.
    for i in range(notches):
        x=(i-(notches-1)/2)*3
        nib=cq.Solid.makeBox(1.1,1.6,top-z0+.2,V(x-.55,y0+h-1.4,z0-.1))
        result=result.cut(nib).clean()
    assert result.isValid() and len(result.Solids())==1
    return result.translate((0,0,-z0)),removed,p

def mesh_audit(path):
    # Read exported binary STL without welding approximate neighboring
    # points, exact float coordinates only. Any degenerate triangle,
    # nonmanifold/boundary edge or disconnected vertex graph fails.
    import struct,collections,math
    data=Path(path).read_bytes(); n=struct.unpack_from('<I',data,80)[0]
    assert len(data)==84+50*n
    edges=collections.Counter(); vertices={}
    parent=[]
    def vid(p):
        if p not in vertices:
            vertices[p]=len(parent);parent.append(len(parent))
        return vertices[p]
    def root(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]];i=parent[i]
        return i
    deg=0; directed=collections.Counter(); sv=0
    for i in range(n):
        a=struct.unpack_from('<12fH',data,84+i*50)
        p,q,r=tuple(a[3:6]),tuple(a[6:9]),tuple(a[9:12])
        u=tuple(y-x for x,y in zip(p,q));v=tuple(y-x for x,y in zip(p,r))
        cross=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
        if sum(x*x for x in cross)<1e-18:deg+=1
        sv+=(p[0]*(q[1]*r[2]-q[2]*r[1])+p[1]*(q[2]*r[0]-q[0]*r[2])+p[2]*(q[0]*r[1]-q[1]*r[0]))/6
        ids=[vid(x) for x in (p,q,r)]
        for x,y in zip(ids,ids[1:]+ids[:1]):
            edges[tuple(sorted((x,y)))]+=1
            directed[x,y]+=1
            parent[root(x)]=root(y)
    report=dict(triangles=n,degenerate=deg,boundary_edges=sum(k==1 for k in edges.values()),nonmanifold_edges=sum(k>2 for k in edges.values()),winding_conflict_edges=sum(directed[x,y]!=directed[y,x] for x,y in edges),connected_components=len({root(i) for i in range(len(parent))}),mesh_signed_volume_mm3=sv)
    report['topology_pass']=not any(report[k] for k in ('degenerate','boundary_edges','nonmanifold_edges','winding_conflict_edges')) and report['connected_components']==1 and sv>0
    return report

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',default='out');ap.add_argument('--kind',choices=['upper','full','all'],default='all');a=ap.parse_args()
    out=Path(a.out);out.mkdir(exist_ok=True,parents=True); reports=[]
    for kind in ['upper','full'] if a.kind=='all' else [a.kind]:
        prev=0
        for i,c in enumerate([0,.15,.30],1):
            s,removed,p=coupon(kind,c,i)
            assert removed>prev
            prev=removed
            name=f'{kind}-{i}-notch-{round(c*100):02d}'; step=out/(name+'.step');stl=out/(name+'.stl')
            cq.exporters.export(s,str(step));cq.exporters.export(s,str(stl),tolerance=.025,angularTolerance=.1)
            m=mesh_audit(stl)
            rt=cq.importers.importStep(str(step)).val()
            bb=s.BoundingBox()
            data=dict(kind=kind,notches=i,clearance_total_mm=c,seat=p.__dict__,removed_mm3=removed,volume_mm3=s.Volume(),brep_valid=s.isValid(),brep_solids=len(s.Solids()),step_roundtrip_valid=rt.isValid(),step_volume_delta_mm3=rt.Volume()-s.Volume(),bbox_mm=[bb.xlen,bb.ylen,bb.zlen],mesh=m)
            reports.append(data)
            print(json.dumps(data),flush=True)
            (out/'audit.json').write_text(json.dumps(reports,indent=2)+'\n')
if __name__=='__main__':main()
