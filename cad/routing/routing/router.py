"""Conservative routing of circular-channel centerlines, all distances in mm.
Analytic solid/void fields and optional VTK signed distance on a watertight STL.
The certificate covers the union of radius-r capsules, NOT arbitrary mitered sweeps.
"""
from __future__ import annotations
import heapq, itertools, math, json
from pathlib import Path
import numpy as np


def box_sdf(p, lo, hi):
    q=np.maximum(np.asarray(lo)-p,p-np.asarray(hi))
    return float(np.linalg.norm(np.maximum(q,0))+min(max(q),0))

def segment_dist(p,a,b):
    a=np.asarray(a); v=np.asarray(b)-a; d=float(v@v)
    t=np.clip((p-a)@v/d,0,1) if d else 0
    return float(np.linalg.norm(p-a-t*v))

def cylinder_sdf(p, center, radius, zmin, zmax):
    q=np.array([np.linalg.norm(p[:2]-center)-radius, max(zmin-p[2],p[2]-zmax)])
    return float(np.linalg.norm(np.maximum(q,0))+min(max(q),0))

class MeshField:
    """Positive inside material. Input must be an un-routed, outward-wound closed mesh."""
    def __init__(self,path):
        import vtk
        import trimesh
        mesh=trimesh.load_mesh(path,process=True)
        if not (mesh.is_watertight and mesh.is_winding_consistent and mesh.volume>0):
            raise ValueError('Host STL must be closed, consistently outward wound, and positive volume')
        reader=vtk.vtkSTLReader(); reader.SetFileName(str(path)); reader.Update()
        self._dist=vtk.vtkImplicitPolyDataDistance(); self._dist.SetInput(reader.GetOutput())
    def __call__(self,p):
        return -self._dist.EvaluateFunction(tuple(map(float,p)))

class Field:
    def __init__(self, cfg, net, routes, mesh=None):
        self.cfg=cfg; self.net=net; self.routes=routes; self.mesh=mesh
        self.lo=np.array(cfg['host']['lo'],float); self.hi=np.array(cfg['host']['hi'],float)
        self.obstacles=[]
        for v in cfg.get('obstacles',[]):
            self.obstacles.append(v)
        # Own named access bores are deliberately permitted junctions.
        for n in cfg['nets']:
            if n['id']==net['id']: continue
            self.obstacles.extend(n.get('ports',[]))
        self.host_error=float(cfg.get('host_error',0))
    def distances(self,p):
        p=np.asarray(p,float)
        vals=[('host', (self.mesh(p) if self.mesh else -box_sdf(p,self.lo,self.hi))-self.host_error)]
        for o in self.obstacles:
            if o['kind']=='box': d=box_sdf(p,o['lo'],o['hi'])
            elif o['kind']=='cylinder': d=cylinder_sdf(p,np.asarray(o['center']),o['radius'],o['zmin'],o['zmax'])
            else: raise ValueError('Unknown obstacle '+str(o))
            vals.append((o['id'],d))
        for r in self.routes:
            pts=r['points']; d=min(segment_dist(p,a,b) for a,b in zip(pts,pts[1:]))-r['radius']
            vals.append((r['id'],d))
        return vals
    def clearance(self,p): return min(d for _,d in self.distances(p))

# Each distance field is 1-Lipschitz. With uniformly spaced samples, the
# minimum between samples is no less than min(sample distance)-spacing/2.
def segment_bound(field,a,b,spacing=.15):
    a=np.asarray(a,float); b=np.asarray(b,float); L=float(np.linalg.norm(b-a))
    n=max(1,math.ceil(L/spacing)); ds=[field.clearance(a+(b-a)*i/n) for i in range(n+1)]
    return min(ds)-L/(2*n)

def certify(field,points,radius,wall,spacing=.15):
    bounds=[segment_bound(field,a,b,spacing)-radius for a,b in zip(points,points[1:])]
    return {'passed':bool(bounds and min(bounds)>=wall-1e-8),'min_wall_lower_bound':min(bounds) if bounds else None,
            'segments':len(bounds),'sample_spacing_max':spacing}

def route(cfg, net, prior, mesh=None):
    field=Field(cfg,net,prior,mesh); step=float(cfg.get('grid',.5)); radius=float(net.get('radius',cfg['radius']))
    wall=float(cfg['wall']); target=radius+wall+float(cfg.get('margin',.1)); pref=radius+float(cfg.get('preferred_wall',.8))
    start=np.array(net['start'],float); goal=np.array(net['goal'],float)
    # Grid centered at start. Endpoints are connected explicitly, never silently snapped.
    origin=start.copy(); goal_idx=tuple(np.rint((goal-origin)/step).astype(int)); start_idx=(0,0,0)
    def point(i): return origin+step*np.asarray(i)
    if field.clearance(start)<target or field.clearance(goal)<target: raise ValueError(net['id']+': endpoint lacks clearance (check port or host)')
    if segment_bound(field,point(goal_idx),goal)<target: raise ValueError(net['id']+': goal grid connector lacks clearance; reduce grid spacing')
    if segment_bound(field,start,goal)>=target: pts=[start,goal]
    else:
        offsets=[d for d in itertools.product((-1,0,1),repeat=3) if d!=(0,0,0)]
        moves=[(d,step*math.sqrt(sum(x*x for x in d))) for d in offsets]
        cache={}
        def clearance(i):
            if i not in cache: cache[i]=field.clearance(point(i))
            return cache[i]
        def h(i): return step*math.dist(i,goal_idx)
        pq=[(h(start_idx),0.,start_idx)]; costs={start_idx:0.}; parents={}; expanded=0
        while pq:
            _,g,u=heapq.heappop(pq)
            if g>costs[u]+1e-9: continue
            if u==goal_idx: break
            expanded+=1
            if expanded>cfg.get('max_expansions',150000): raise ValueError(net['id']+': search budget exhausted')
            cu=clearance(u)
            for d,length in moves:
                v=tuple(a+b for a,b in zip(u,d)); pv=point(v)
                if np.any(pv<field.lo) or np.any(pv>field.hi): continue
                cv=clearance(v)
                if cv<target: continue
                # Endpoint bounds can certify the whole grid edge; otherwise sample it.
                if min(cu,cv)-length/2<target and segment_bound(field,point(u),pv)<target: continue
                ng=g+length*(1+.3*max(0,pref-min(cu,cv)))
                if ng<costs.get(v,float('inf'))-1e-9:
                    costs[v]=ng; parents[v]=u; heapq.heappush(pq,(ng+h(v),ng,v))
        else: raise ValueError(net['id']+': no route at requested wall and resolution')
        idx=[goal_idx]
        while idx[-1]!=start_idx: idx.append(parents[idx[-1]])
        pts=[point(i) for i in reversed(idx)]
        if np.linalg.norm(pts[-1]-goal)>1e-9: pts.append(goal)
        # Greedy visibility shortcuts, each independently clearance-certified.
        simple=[pts[0]]; i=0
        while i<len(pts)-1:
            j=len(pts)-1
            while j>i+1 and segment_bound(field,pts[i],pts[j])<target: j-=1
            simple.append(pts[j]); i=j
        pts=simple
    pts=np.round(np.asarray(pts),6).tolist()
    cert=certify(field,pts,radius,wall)
    if not cert['passed']: raise ValueError(net['id']+': final clearance certificate failed')
    # Direction changes are diagnostics, not a bend-radius certification.
    turns=[]
    for a,b,c in zip(pts,pts[1:],pts[2:]):
        u=np.asarray(b)-a; v=np.asarray(c)-b
        turns.append(math.degrees(math.acos(np.clip((u@v)/np.linalg.norm(u)/np.linalg.norm(v),-1,1))))
    return {'id':net['id'],'radius':radius,'points':pts,'length':sum(math.dist(a,b) for a,b in zip(pts,pts[1:])),
            'max_turn_deg':max(turns,default=0),'certificate':cert,'allowed_ports':[p['id'] for p in net.get('ports',[])]}

def solve(cfg, base=Path('.')):
    if cfg['wall']<.4: raise ValueError('Minimum wall must be >= 0.4 mm')
    if cfg['radius']<=0 or cfg.get('grid',.5)<=0 or cfg.get('margin',.1)<0 or cfg.get('host_error',0)<0: raise ValueError('Radius and grid must be positive; margins nonnegative')
    if any(n.get('radius',cfg['radius'])<=0 or math.dist(n['start'],n['goal'])<1e-8 for n in cfg['nets']): raise ValueError('Each net requires distinct endpoints and positive radius')
    if any(a>=b for a,b in zip(cfg['host']['lo'],cfg['host']['hi'])): raise ValueError('Invalid host bounds')
    mesh=MeshField(base/cfg['host']['mesh']) if 'mesh' in cfg['host'] else None
    routes=[]
    for net in cfg['nets']:
        if any(r['id']==net['id'] for r in routes): raise ValueError('Duplicate net id')
        routes.append(route(cfg,net,routes,mesh))
    # Recheck ALL nets against ALL other channels, not merely previously routed ones.
    for net,r in zip(cfg['nets'],routes):
        r['certificate']=certify(Field(cfg,net,[q for q in routes if q is not r],mesh),r['points'],r['radius'],cfg['wall'])
        if not r['certificate']['passed']: raise ValueError('Final all-net check failed: '+r['id'])
    return {'status':'centerline-certified','wall_mm':cfg['wall'],'preferred_wall_mm':cfg.get('preferred_wall',.8),
            'model':'ideal radius capsules; own access bores exempt; no physical print or final CAD validation', 'routes':routes}
