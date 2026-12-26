"""Native original seam path from source FeatureScript Sketch7, Sketch8, Sweep1.
16 ordered line/circular arc/cubic Bézier entities. No STEP/mesh input.
Sketch7 initial guesses are original constrained sketch geometry, not mesh samples.
The path is in world XY; radius-1 fillets/4 arcs and spline are preserved as native curves.
"""
import cadquery as cq, math, json
from pathlib import Path
from dataclasses import dataclass
from case_outer import build as stock
# Source sketch entities in mm. Coordinates, unit directions and curve
# parameters retained at source precision to close exact entity endpoints.
# line [point_x, point_y, tangent_x,tangent_y, start_mm,end_mm]
# arc  [center_x,center_y,radius_mm,start_angle,end_angle]
SEGMENTS=[
 ('line', (64.74716024531735,-72.615987480402,0.24061015271746558,-0.9706218390337599,-27.559713243224225,-6.899843041484827),True),
 ('bezier', ((58.11601343301561,-45.8659279290206),(56.45097373509026,-39.18358353131083),(54.78583005025254,-32.50128350496718),(53.120610517889806,-25.819015872713243)),False),
 ('arc', (52.366447517734206,-26.928246798037556,1.0,.24422432881701747,1.608624586341857),False),
 ('arc', (52.177351326253396,-21.931823814505487,4.0,-2.897246558310584,-1.5329680672479362),True),
 ('line',(59.44876780829412,-67.6301443782276,-.24192189559966845,.9702957262759964,46.10000000000003,58.10000000000004),False),
 ('arc',(49.27428857905737,-10.288275099193514,4.0,-4.468042885105482,-2.897246558310587),True),
 ('line',(3.575968015335265,-17.559691581234233,.9702957262759963,.2419218955996686,46.099999999999995,55.374704307671205),False),
 ('arc',(56.338119366466974,-.282155241747295,4.0,-1.3264502315156919,.1047197551196615),False),
 ('line',(65.11724665834116,-45.542882952627824,-.104528463267654,.9945218953682733,45.930453393422964,96.10000000000005),False),
 ('arc',(59.050148919792725,50.448785045333885,4.0,-4.607669225265027,-3.036872898470136),True),
 ('line',(12.784575690244703,49.60811047016814,.9945218953682733,.10452846326765418,46.1,76.09999999999999),False),
 ('arc',(88.04957807469968,61.5408141063097,4.0,-1.4660765716752373,.1047197551196609),False),
 ('arc',(96.00575323764587,62.377041812450934,4.0,-4.6076692252650275,-3.036872898470134),True),
 ('line',(49.74018000809785,61.53636723728518,.9945218953682733,.10452846326765418,46.1,58.271392725426654),False),
 ('arc',(107.58782748387052,68.62190826670826,1.0,-1.4660765716752377,0.0),False),
 ('line',(108.58782748387052,82.57199913829412,0,1,-13.950090871585857,6.709779330153598),False)]
@dataclass(frozen=True)
class Seam:
    gap: float=.1
    height: float=100

def V(p):return cq.Vector(*p,0) if len(p)==2 else cq.Vector(*p)
def split_bezier(pts,t):
    # Source spline is a degree-3 single-span clamped Bézier. Exact de Casteljau
    # subdivision at the source trim parameter, not mesh-derived geometry.
    p=[V(v) for v in pts];left=[p[0]]
    while len(p)>1:
        p=[a*(1-t)+b*t for a,b in zip(p,p[1:])];left.append(p[0])
    return left
def wire():
    edges=[]
    for kind,p,rev in SEGMENTS:
        if kind=='line':
            x,y,u,v,a,b=p; p0=V((x+u*a,y+v*a));p1=V((x+u*b,y+v*b))
            e=cq.Edge.makeLine(p1,p0) if rev else cq.Edge.makeLine(p0,p1)
        elif kind=='arc':
            x,y,r,a,b=p
            if rev:a,b=b,a
            P=lambda t:V((x+r*math.cos(t),y+r*math.sin(t)))
            e=cq.Edge.makeThreePointArc(P(a),P((a+b)/2),P(b))
        else:
            t=(.02661745814989486-.005697911070796438)/(.027563587993726983-.005697911070796438)
            ps=split_bezier(p,t);e=cq.Edge.makeBezier(ps[::-1] if rev else ps)
        edges.append(e)
    gaps=[(a.endPoint()-b.startPoint()).Length for a,b in zip(edges,edges[1:])]
    assert max(gaps)<1e-6,gaps
    path=cq.Wire.assembleEdges(edges)
    assert path.isValid() and len(path.Edges())==16
    return path,edges,gaps
def tool(p=Seam()):
    w,es,g=wire();e=es[0];s=e.startPoint();t=(e.endPoint()-s).normalized();n=cq.Vector(-t.y,t.x,0)
    a=s-n*p.gap/2; b=s+n*p.gap/2
    dz=cq.Vector(0,0,p.height/2)
    profile=cq.Wire.makePolygon([a-dz,b-dz,b+dz,a+dz],close=True)
    cutter=cq.Solid.sweep(profile,[],w,makeSolid=True,isFrenet=False)
    assert cutter.isValid() and len(cutter.Solids())==1
    return cutter
def main():
    out=Path(__file__).parent/'seam-proof';out.mkdir(exist_ok=True)
    w,es,g=wire();print('path',w.isValid(),w.Length(),max(g),flush=True)
    t=tool();print('tool',t.isValid(),len(t.Solids()),t.Volume(),flush=True)
    s,_=stock()
    v=s.cut(t,t.mirror('YZ')).clean();solids=v.Solids()
    print('partition',v.isValid(),len(solids),[x.Volume() for x in solids],flush=True)
    assert v.isValid() and len(solids)==3 and all(x.isValid() for x in solids)
    a=sorted(solids,key=lambda x:x.Center().x)
    for label,part in zip(['left','center','right'],a):
        cq.exporters.export(part,str(out/(label+'-stock.step')))
        cq.exporters.export(part,str(out/(label+'-stock.stl')),tolerance=.03,angularTolerance=.15)
    cq.exporters.export(t,str(out/'right-seam-cutter.step'))
    v2=s.cut(tool(Seam(gap=.4)),tool(Seam(gap=.4)).mirror('YZ')).clean()
    assert v2.isValid() and len(v2.Solids())==3 and v2.Volume()<v.Volume()
    (out/'native-seam-proof.json').write_text(json.dumps(dict(path_length_mm=w.Length(),sketch_edges=len(es),max_join_gap_mm=max(g),source_gap_mm=.1,source_stock_volume_mm3=s.Volume(),split_volume_mm3=v.Volume(),removed_gap_mm3=s.Volume()-v.Volume(),parts=[dict(label=label,valid=part.isValid(),volume_mm3=part.Volume(),bbox=[part.BoundingBox().xmin,part.BoundingBox().xmax,part.BoundingBox().ymin,part.BoundingBox().ymax]) for label,part in zip(['left','center','right'],a)],wider_gap_edit=dict(gap_mm=.4,valid=v2.isValid(),solids=len(v2.Solids()),volume_mm3=v2.Volume())),indent=2))
if __name__=='__main__':main()
