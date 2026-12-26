"""Native direct transfer alternative: explicit female/male ownership, independent narrow high scarf gap.
Kernel diagnostic; no production release until complete body, raw mesh, and route guards pass.
"""
from integrate_full_direct import *
def high_gap(r):
    vs=[-5.8,-5.5,-4.2,-3.87809173,4.2,4.5,5.5,5.8];gx=.4/math.cos(math.radians(r.alpha))
    def prof(z):
        xs=[]
        for v in vs:
            w=R.wy(v);base=R.baseline(v,r)+w*R.dbase(z,r);g=.1+w*(gx-.1);xs.append((base-g/2,base+g/2))
        ps=[V(xx[0],v,z) for xx,v in zip(xs,vs)]+[V(xx[1],v,z) for xx,v in reversed(list(zip(xs,vs)))]
        return cq.Wire.makePolygon(ps,close=True)
    q=cq.Solid.makeLoft([prof(z) for z in [8,12,20,22.3,23,23.2]],ruled=True).clean();assert q.isValid() and len(q.Solids())==1;return q

def strictvol(q):return q.Volume(1e-8) if q.Solids() else 0.
def checked_add(a,b,lab):
    ovshape=intersect(a,b);q=clean_fuse(a,b);default=q.Volume()-(a.Volume()+b.Volume()-ovshape.Volume());av,bv,ov,cv=map(strictvol,[a,b,ovshape,q]);err=cv-(av+bv-ov);print(lab,'union',av,bv,ov,cv,'adaptive error',err,'default',default,'solids',len(q.Solids()),'valid',q.isValid(),flush=True);assert abs(err)<.02 and q.isValid(),(lab,err);return q

def checked_cut(a,b,lab):
    ovshape=intersect(a,b);q=clean_cut(a,b);default=q.Volume()-(a.Volume()-ovshape.Volume());av,ov,cv=map(strictvol,[a,ovshape,q]);err=cv-(av-ov);rem=overlaps(q,b);print(lab,'cut',av,ov,cv,'adaptive error',err,'default',default,'remaining',rem,'solids',len(q.Solids()),'valid',q.isValid(),flush=True);assert abs(err)<.02 and rem<.02 and q.isValid(),(lab,err,rem);return q

def context():
    a=load(Path(os.environ.get('M4_CENTER','../../center-thumb-u/out/center-u-m4-thumb-review.step')));print('loaded latest source center',flush=True);b=load(Path(os.environ.get('M4_RIGHT','../../porta-geometry/wiring-native/out/right-regular-thumb-stacked-miter.step')));print('loaded latest source right',flush=True)
    rr,ma,mb,acc,sh,pi,g,bg,screw,driver,heater,_=rear_setup('right');r=R.RearPatch();gaptool=trans(high_gap(r),r.cross_x,r.y,r.yaw);stock=load(Path('../../porta-geometry/deliver/native-outer-stock.step'));old=seam_tool(Seam(gap=.2));gap=intersect(intersect(stock,rr),old)
    neg=load(Path('../../negative-refinement/v9-final-checkpoint/negative-0.05.step'));ks=[neg.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0)) for k in keys()]
    root=Path('../../porta-geometry'); routes=[load(root/'wiring-native/out'/n) for n in ['right-top-row-miter-tool.step','right-row-1-miter-tool.step','right-row-0-miter-tool.step','right-thumb-all-stacked-miter-tool.step']]
    for path in [Path('../../center-regular-u/out/row-0-nominal-center-tool.step'),Path('../../center-regular-u/out/row-1-nominal-center-tool.step'),Path('../../center-regular-u/out/row2-with-source-informed-center-mouth-tool.step'),Path('../../center-thumb-u/out/thumb-native-center-tool.step')]:
        tool=cq.importers.importStep(str(path)).val();assert tool.isValid();routes.extend(tool.Solids())
    p=Joint(slope=r.slope,z_cross=r.z,body_z=23,shaft_r=2.5,access_r=4.05,pilot_length=5.7)
    relief=trans(cyl(p,p.insert_face-p.n*.05,p.insert_od/2+p.wall+.25,p.insert_len+.1),r.cross_x,r.y,r.yaw)
    assert overlaps(relief,bg)<1e-5
    for w in routes+ks: assert overlaps(relief,w)<1e-5,('side boss clearance source collision',overlaps(relief,w))
    for body in [g,bg]:
        assert body.cut(stock).Volume()<1e-5
        for w in routes+ks: assert overlaps(body,w)<1e-5,('guard collision',overlaps(body,w))
    for w in routes+ks:
        if overlaps(gap,w)>1e-7:gap=checked_cut(gap,w,'source feature trim')
    return a,b,rr,ma,mb,gaptool,gap,acc,sh,pi,g,bg,screw,driver,heater,relief

# Center checkpoint helper only; exploratory whole-side main intentionally excluded.
