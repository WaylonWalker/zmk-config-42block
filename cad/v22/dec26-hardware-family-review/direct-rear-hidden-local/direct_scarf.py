"""New two-part 40° scarf with direct angled M4x8 screw, no splice part.
Pure native features; support slopes in original bottom-down orientation.
"""
import math,json
from pathlib import Path
from dataclasses import dataclass,asdict,replace
import cadquery as cq
from proof_coupon import mesh,valid
V=cq.Vector
@dataclass(frozen=True)
class Joint:
    slope:float=.84
    seam_gap:float=.4
    z_cross:float=8.0
    grip:float=2.6
    screw_length:float=8
    head_h:float=4
    head_r:float=3.5
    shank_r:float=2
    shaft_r:float=2.25
    access_r:float=3.8
    pilot_r:float=2.8
    pilot_length:float=5.2
    insert_od:float=6.3
    insert_len:float=4
    wall:float=1.0
    body_x:float=16
    body_y:float=9
    body_z:float=18
    peak_x_shift:float=2.9
    @property
    def th(self):return math.atan(self.slope)
    @property
    def n(self):return V(-math.cos(self.th),0,math.sin(self.th))
    @property
    def up(self):return V(math.sin(self.th),0,math.cos(self.th))
    @property
    def cross(self):return V(0,0,self.z_cross)
    @property
    def seat(self):return self.cross-self.n*self.grip
    @property
    def insert_face(self):return self.cross+self.n*self.seam_gap/2
    @property
    def head_face(self):return self.seat-self.n*self.head_h

def extrude_xz(points,y0,y1):
    w=cq.Wire.makePolygon([V(x,y0,z) for x,z in points],close=True)
    return cq.Solid.extrudeLinear(w,[],V(0,y1-y0,0))
def seam_x(p,z,offset=0):
    # n dot (P-cross)=offset
    return p.slope*(z-p.z_cross)-offset/math.cos(p.th)
def partition(p):
    z=p.body_z;l=p.body_x;w=p.body_y
    a=extrude_xz([(-l,0),(seam_x(p,0,p.seam_gap/2),0),(seam_x(p,z,p.seam_gap/2),z),(-l,z)],-w,w)
    b=extrude_xz([(seam_x(p,0,-p.seam_gap/2),0),(l,0),(l,z),(seam_x(p,z,-p.seam_gap/2),z)],-w,w)
    valid(a,'center stock');valid(b,'side stock')
    return a,b
def angled_tear(p,a,length,r):
    # q along world Y and v along p.up; angled hole axis along n.
    # v-normal max downward world contribution sin(theta_local)*up.z.
    theta=math.asin(math.sin(p.th)/p.up.z)
    # Tangent arc trimmed at theta; upper roof planes have downward world angle <= atan(.84).
    q=r*math.cos(theta);v=r*math.sin(theta);k=math.tan(theta)
    pt=lambda x,z:a+V(0,x,0)+p.up*z
    A,B,D,C=pt(q,v),pt(-q,v),pt(0,-r),pt(0,v+q/k)
    w=cq.Wire.assembleEdges([cq.Edge.makeThreePointArc(A,D,B),cq.Edge.makeLine(B,C),cq.Edge.makeLine(C,A)])
    return cq.Solid.extrudeLinear(w,[],p.n*length)
def access_well(p):
    # Bottom-open pocket with inclined bearing ceiling normal to screw, and
    # opposite roof slope no steeper than support-friendly 40° from vertical.
    # The roof includes tilted head and driver envelopes.
    x0=p.seat.x-p.access_r*p.up.x-.3
    xp=p.seat.x+p.peak_x_shift
    z0=p.seat.z+(x0-p.seat.x)/p.slope;zp=p.seat.z+(xp-p.seat.x)/p.slope
    x1=xp+(zp+.2)*p.slope
    return extrude_xz([(x0,-.2),(x1,-.2),(xp,zp),(x0,z0)],-p.access_r,p.access_r)
def cyl(p,pt,r,l):return cq.Solid.makeCylinder(r,l,pt,p.n)
def cutters(p):
    acc=access_well(p)
    shaft=angled_tear(p,p.seat-.05*p.n,p.grip+.15,p.shaft_r)
    pilot=angled_tear(p,p.insert_face-.05*p.n,p.pilot_length+.05,p.pilot_r)
    return acc,shaft,pilot

def build(p):
    center,side=partition(p)
    acc,shaft,pilot=cutters(p)
    guard=cyl(p,p.insert_face,p.insert_od/2+p.wall,p.insert_len)
    guard_missing=guard.cut(center).Volume()
    # Positive guard includes material that will intentionally become pilot.
    assert guard_missing<1e-5,guard_missing
    center=center.cut(pilot).clean()
    side=side.cut(acc,shaft).clean()
    valid(center,'center');valid(side,'side')
    screw=cyl(p,p.head_face,p.head_r,p.head_h).fuse(cyl(p,p.seat,p.shank_r,p.screw_length)).clean()
    driver=cyl(p,p.head_face-p.n*20,1.5,20)
    heater=cyl(p,p.insert_face-p.n*15,p.insert_od/2,15)
    overlap=dict(screw=[center.intersect(screw).Volume(),side.intersect(screw).Volume()],
       driver=[center.intersect(driver).Volume(),side.intersect(driver).Volume()],
       heater_center_before_assembly=center.intersect(heater).Volume(),
       mating=center.intersect(side).Volume())
    assert max(overlap['screw']+overlap['driver']+[overlap['heater_center_before_assembly'],overlap['mating']])<1e-5,overlap
    # side separates laterally away, since scarf is plane monotonic with z.
    separation=[(x,center.intersect(side.translate((x,0,0))).Volume()) for x in [0,.5,2,5,10,20]]
    assert max(v for _,v in separation)<1e-5,separation
    bottom=min(screw.BoundingBox().zmin,screw.BoundingBox().zmax)
    engaged=min(p.insert_len,p.screw_length-p.grip-p.seam_gap/2)
    return center,side,dict(params=asdict(p),derived=dict(scarf_angle_deg=math.degrees(p.th),screw_axis_deg_above_horizontal=math.degrees(p.th),grip_to_insert_face=p.grip+p.seam_gap/2,engagement=engaged,head_clearance_above_bed=bottom,insert_guard_radial=p.wall),guard_missing=guard_missing,overlap=overlap,separation=separation,volume=[center.Volume(),side.Volume()])
def main():
    p=Joint()
    for name,pp in [('nominal',p),('loose-gap',replace(p,seam_gap=.5))]:
        a,b,rep=build(pp)
        out=Path('coupon-output')/name;out.mkdir(parents=True,exist_ok=True)
        for n,s in [('center',a),('side',b)]:
            cq.exporters.export(s,str(out/(n+'.step')))
            z=cq.importers.importStep(str(out/(n+'.step'))).val();valid(z,'roundtrip '+n)
            assert abs(z.Volume()-s.Volume())<1e-5
            rep[n+'_mesh']=mesh(out/(n+'-flat-print.stl'),s)
        (out/'proof.json').write_text(json.dumps(rep,indent=2));print(name,json.dumps(rep),flush=True)
if __name__=='__main__':main()
