"""Build-support-oriented underside splice bridge on native outer stock.
No imported reference shapes. Test actual positions against regenerated v4
negative and outer stock before labeling station feasible.
"""
import json,math,sys
from pathlib import Path
from dataclasses import dataclass,asdict,replace
import cadquery as cq
from case_outer import build as build_stock
from assemble_negative_v4 import build as build_negative
V=cq.Vector
@dataclass(frozen=True)
class Bridge:
    half_spacing:float=7.1
    key_radius:float=6.1
    rise:float=3.0
    clearance:float=.25
    link_halfwidth:float=3.5
    screw_r:float=2
    screw_head_r:float=3.5
    screw_head_h:float=4.0
    access_z:float=4.15
    screw_pass_r:float=2.25
    pilot_r:float=2.8
    insert_od:float=6.3
    insert_len:float=4
    screw_len:float=8
    roof_clear:float=.75
    guard:float=.8
    seam_gap:float=.4
    wire_halfwidth:float=3
    wire_y:float=-28
    wire_base_depth:float=1.0
    slope:float=.84 # horizontal inward movement / upward rise: atan(.84)=40.03 deg
    tip_r:float=.05
    @property
    def installed_shift(self):return self.access_z+self.clearance/self.slope
    @property
    def pocket_radius(self):return self.key_radius+self.clearance
    @property
    def insert_start(self):return self.access_z+(self.pocket_radius-self.insert_od/2)/self.slope+.2
    @property
    def blind_top(self):return max(self.insert_start+self.insert_len+.7,self.screw_len+self.installed_shift+.1)
    @property
    def tip(self):return self.blind_top+(self.pilot_r-self.tip_r)/self.slope

def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def cone(x,y,z0,r0,r1,height):return cq.Solid.makeCone(r0,r1,height,V(x,y,z0))
def cyl(x,y,z0,r,h):return cq.Solid.makeCylinder(r,h,V(x,y,z0))
def link(cx,cy,x0,x1,halfwidth,rise,z0=0,slope=.84):
    # In YZ: positive solid section narrows <=45deg at each roof side.
    pts=[(cy-halfwidth,z0),(cy+halfwidth,z0),(cy+halfwidth-rise*slope,z0+rise),(cy-halfwidth+rise*slope,z0+rise)]
    # point apex omitted duplicate
    pp=[]
    for y,z in pts:
        p=V(cx+x0,y,z)
        if not pp or (p-pp[-1]).Length>1e-9:pp.append(p)
    w=cq.Wire.makePolygon(pp,close=True)
    return cq.Solid.extrudeLinear(w,[],V(x1-x0,0,0))

def cut_tools(cx,cy,p):
    # 40-degree downward-open tapered recess above a vertical head-access well.
    # A blind insert bore ends with a tiny 0.1-mm native terminal face.
    wells=[]
    for dx in [-p.half_spacing,p.half_spacing]:
        x=cx+dx
        access=cyl(x,cy,-.1,p.pocket_radius,p.access_z+.1)
        w=access.fuse(cone(x,cy,p.access_z,p.pocket_radius,p.tip_r,(p.pocket_radius-p.tip_r)/p.slope)).clean()
        pil=cyl(x,cy,0,p.pilot_r,p.blind_top)
        w=w.fuse(pil,cone(x,cy,p.blind_top,p.pilot_r,p.tip_r,(p.pilot_r-p.tip_r)/p.slope)).clean()
        wells.append(w)
    half=p.link_halfwidth+p.clearance
    lower=box(cx-p.half_spacing,cx+p.half_spacing,cy-half,cy+half,-.1,p.access_z)
    l=lower.fuse(link(cx,cy,-p.half_spacing,p.half_spacing,half,(half-p.tip_r)/p.slope,p.access_z,p.slope)).clean()
    return wells[0].fuse(wells[1],l).clean(),wells

def key(cx,cy,p):
    parts=[]
    for dx in [-p.half_spacing,p.half_spacing]:
        x=cx+dx
        end=cone(x,cy,0,p.key_radius,p.key_radius-p.rise*p.slope,p.rise)
        parts.append(end)
    l=link(cx,cy,-p.half_spacing,p.half_spacing,p.link_halfwidth,p.rise,slope=p.slope)
    q=parts[0].fuse(parts[1],l).clean()
    for dx in [-p.half_spacing,p.half_spacing]:
        x=cx+dx
        q=q.cut(cyl(x,cy,-.1,p.screw_pass_r,p.rise+.2)).clean()
    assert q.isValid() and len(q.Solids())==1
    return q

def screw(cx,cy,p):
    # Smooth M4 socket head proxy, length measured under 4mm cylindrical head.
    base=p.installed_shift
    return cyl(cx,cy,base-p.screw_head_h,p.screw_head_r,p.screw_head_h).fuse(cyl(cx,cy,base,p.screw_r,p.screw_len)).clean()
def overlaps(a,b):
    aa=a.BoundingBox();bb=b.BoundingBox()
    if aa.xmax<bb.xmin-1e-6 or aa.xmin>bb.xmax+1e-6 or aa.ymax<bb.ymin-1e-6 or aa.ymin>bb.ymax+1e-6 or aa.zmax<bb.zmin-1e-6 or aa.zmin>bb.zmax+1e-6:return 0.0
    return a.intersect(b).Volume()
def pos_tools(negative):
    d=json.loads(Path(__file__).with_name('layout.json').read_text())
    out={}
    for hand in ('right','left'):
        l=[]
        for i,k in enumerate(d[hand]):
            s=negative.mirror('YZ') if k.get('mirror_x',False) else negative
            s=s.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],k.get('z',0)))
            l.append((i+1,s))
        out[hand]=l
    return out

def inspect_candidate(stock,tools,cx,cy,p,hand):
    recess,wells=cut_tools(cx,cy,p)
    roi=recess.intersect(box(-200,200,-150,150,0,26))
    outside=roi.cut(stock).Volume()
    impacts=[(i,overlaps(roi,t)) for i,t in tools[hand]]
    impacts=[(i,v) for i,v in impacts if v>1e-5]
    # Guard: conservative cylinder around screw insert, same height as real insert and blind roof.
    gs=[]
    for dx in (-p.half_spacing,p.half_spacing):
        x=cx+dx
        g=cyl(x,cy,p.insert_start,p.insert_od/2+p.guard,p.insert_len+.5)
        o=g.cut(stock).Volume()
        it=[(i,overlaps(g,t)) for i,t in tools[hand]]
        gs.append({'x':x,'guard_outside':o,'key_impacts':[(i,v) for i,v in it if v>1e-5]})
    return dict(cx=cx,cy=cy,hand=hand,stock_outside=outside,tool_impacts=impacts,insert_guards=gs)
def main():
    stock,_=build_stock(); neg=build_negative(); tools=pos_tools(neg)
    candidates=[]
    for name,p,centers in [
         ('rear',Bridge(insert_len=6,screw_len=10),[(108,69),(108,70),(108,70.6),(108,71),(107,70.6),(109,70.6),(110,70.6),(111,70.6),(112,70.6),(113,70.6),(105,70.6),(104,70.6)]),
         ('front',Bridge(),[(56.5,-41),(57,-40.5),(57,-41),(56.5,-40),(56,-40),(57,-39),(58,-40.5),(56,-42)])]:
        for x,y in centers:
            r=inspect_candidate(stock,tools,x,y,p,'right')
            print(name,json.dumps(r),flush=True);candidates.append((name,r))
    Path('candidate-scan.json').write_text(json.dumps(candidates,indent=2))
if __name__=='__main__':main()
