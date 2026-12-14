"""Emit one continuous Sculta tube per net, with conservative miter audit."""
import math,json
from pathlib import Path
from routing.router import Field, MeshField, certify

SEGS=32
# Reserve 1 micron for decimal serialization and ordinary numerical noise.
EPS=.001

def fmt(v): return f'{float(v):.8f}'.rstrip('0').rstrip('.') or '0'
def vec(v): return '('+','.join(fmt(x) for x in v)+')'
def primitive(o):
    if o['kind']=='box':
        lo,hi=o['lo'],o['hi']; return 'box('+','.join(fmt(b-a) for a,b in zip(lo,hi))+',at='+vec([(a+b)/2 for a,b in zip(lo,hi)])+')'
    return f'cyl({fmt(o["radius"])},{fmt(o["zmax"]-o["zmin"])},segs=64,at={vec([*o["center"],0])},z0={fmt(o["zmin"])})'

def envelope(route):
    """The swept ring at each joint is bounded by radius * sec(turn/2).
    Convexity of each inflated segment capsule bounds its connecting faces.
    Reject short segments where miter planes could reverse the sweep.
    """
    pts=route['points']; r=route['radius']; shifts=[0.]; max_angle=0.
    for a,b,c in zip(pts,pts[1:],pts[2:]):
        u=[y-x for x,y in zip(a,b)]; v=[y-x for x,y in zip(b,c)]
        nu=math.hypot(*u); nv=math.hypot(*v)
        if min(nu,nv)<1e-9: raise ValueError('Duplicate sweep point')
        angle=math.acos(max(-1.,min(1.,sum(x*y for x,y in zip(u,v))/(nu*nv))))
        if angle>=math.pi-1e-6: raise ValueError('Sweep reverses direction')
        shifts.append(r*math.tan(angle/2)); max_angle=max(max_angle,angle)
    shifts.append(0.)
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        if math.dist(a,b)<=shifts[i]+shifts[i+1]+EPS: raise ValueError(route['id']+': segment too short for safe miter')
    return r/math.cos(max_angle/2)+EPS

def audit_sweeps(cfg,result,base=Path('.')):
    mesh=MeshField(base/cfg['host']['mesh']) if 'mesh' in cfg['host'] else None
    expanded=[dict(r,radius=envelope(r)) for r in result['routes']]
    checks=[]
    for net,r in zip(cfg['nets'],expanded):
        cert=certify(Field(cfg,net,[q for q in expanded if q is not r],mesh),r['points'],r['radius'],cfg['wall'])
        checks.append(dict(id=r['id'],envelope_radius_mm=r['radius'],**cert))
        if not cert['passed']: raise ValueError(r['id']+': miter envelope violates wall; increase routing margin or soften bends')
    return {'passed':True,'profile_segments':SEGS,'minimum_wall_mm':min(c['min_wall_lower_bound'] for c in checks),'routes':checks,
            'scope':'conservative miter envelope versus nominal host and non-exempt voids; not final CAD or print validation'}

def emit(cfg,result,preview=False):
    lines=['# Porta trace router v0.2; one continuous tube per net. Dimensions mm.','units("mm")']
    if not preview:
        if 'mesh' in cfg['host']: lines.append('coupon = load('+json.dumps(cfg['host']['mesh'])+')')
        else: lines.append('coupon = '+primitive(dict(kind='box',**cfg['host'])))
    if not preview:
        # Open ports first: avoid creating temporarily sealed interior cavities.
        for i,o in enumerate(cfg.get('obstacles',[])+[p for n in cfg['nets'] for p in n.get('ports',[])]):
            lines.append(f'_void{i} = '+primitive(o)); lines.append(f'coupon = coupon | cut(_void{i})')
    for i,r in enumerate(result['routes']):
        name=f'trace_{i}' if preview else f'_trace_{i}'
        lines.append(f'{name} = tube([{",".join(vec(p) for p in r["points"])}],r={fmt(r["radius"])},segs={SEGS})')
        if not preview: lines.append(f'coupon = coupon | cut({name})')
    return '\n'.join(lines)+'\n'
