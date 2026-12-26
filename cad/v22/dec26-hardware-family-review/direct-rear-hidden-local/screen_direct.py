"""Station screen with native generated V9a negative and original source seam path.
Original STL point occupancy used for QC only: candidate geometry never imports it.
"""
from direct_scarf import *
from seam_native import wire as seam_wire
from layout_exact import build as keys
import vtk,numpy as np
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy
from bridge_seam import overlaps
def seam_point(y):
    w,es,g=seam_wire()
    for e in es:
        a=e.startPoint();b=e.endPoint()
        if min(a.y,b.y)-1e-9<=y<=max(a.y,b.y)+1e-9 and abs(a.y-b.y)>1e-8:
            lo,hi=0.,1.;ascending=b.y>a.y
            for _ in range(50):
                t=(lo+hi)/2;z=e.positionAt(t)
                if (z.y<y)==ascending:lo=t
                else:hi=t
            t=(lo+hi)/2;pos=e.positionAt(t)
            ta=e.positionAt(max(0,t-1e-5));tb=e.positionAt(min(1,t+1e-5))
            d=(tb-ta).normalized()
            normal=V(abs(d.y),(-d.x if d.y>=0 else d.x),0).normalized()
            return (pos.x,y,math.degrees(math.atan2(normal.y,normal.x)))
    raise ValueError(y)
def trans(s,x,y,ang):return s.rotate((0,0,0),(0,0,1),ang).translate((x,y,0))
def vtk_reader(path):
    r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update()
    return r.GetOutput()
def inside(pd,ps):
    pu=vtk.vtkPolyData();pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(np.asarray(ps,dtype=np.float64)));pu.SetPoints(pts)
    sel=vtk.vtkSelectEnclosedPoints();sel.SetInputData(pu);sel.SetSurfaceData(pd);sel.SetTolerance(1e-6);sel.Update()
    return vtk_to_numpy(sel.GetOutput().GetPointData().GetArray('SelectedPoints')).astype(bool)
def material_samples(p,x,y,ang,parts):
    a=np.array([p.insert_face.x,p.insert_face.y,p.insert_face.z]);n=np.array([p.n.x,p.n.y,p.n.z]);u=np.array([p.up.x,p.up.y,p.up.z]);v=np.array([0,1.,0])
    guard=np.array([a+n*t+u*r*math.cos(q)+v*r*math.sin(q) for t in np.linspace(.2,p.insert_len-.1,9) for r in [p.insert_od/2+.4,p.insert_od/2+p.wall] for q in np.linspace(0,2*math.pi,24,endpoint=False)])
    a=np.array([p.seat.x,p.seat.y,p.seat.z])
    bear=np.array([a+n*t+u*r*math.cos(q)+v*r*math.sin(q) for t in [.15,.5,1.,1.7,2.1] for r in [p.shaft_r+.4,p.head_r,p.head_r+.5] for q in np.linspace(0,2*math.pi,24,endpoint=False)])
    rad=math.radians(ang);rot=np.array([[math.cos(rad),-math.sin(rad),0],[math.sin(rad),math.cos(rad),0],[0,0,1]])
    out={}
    for tag,ps in [('insert',guard),('bearing',bear)]:
        local=ps@rot.T+[x,y,0]
        # original native seam slit excluded approximately by small sample deviations
        ok=np.zeros(len(local),dtype=bool)
        for part in parts:ok|=inside(part,local)
        out[tag+'_ref_material_pct']=round(ok.mean()*100,2)
        out[tag+'_sample_count']=len(ok)
    return out
def main():
    p=Joint()
    neg=cq.importers.importStep('../../negative-refinement/v9-final-checkpoint/negative-0.05.step').val()
    nt=[(i+1,neg.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0))) for i,k in enumerate(keys())]
    stock=cq.importers.importStep('../../porta-geometry/deliver/native-outer-stock.step').val() # generated native cache
    parts=[vtk_reader('original-center.stl'),vtk_reader('original-right.stl')]
    ac,sh,pi=cutters(p);guard=cyl(p,p.insert_face,p.insert_od/2+p.wall,p.insert_len)
    rows=[]
    for y in [-44.5,-44,-43.5,-43,-42.5,-42,-41,-39,-36,-31,-28,-24,-4,0,15,25,40,53,68,70,72,73]:
        x,y,ang=seam_point(y)
        material=material_samples(p,x,y,ang,parts)
        t=trans(ac.fuse(sh,pi).clean(),x,y,ang)
        gg=trans(guard,x,y,ang)
        switches=[(i,v) for i,k in nt if (v:=overlaps(t,k))>1e-5]
        guardhits=[(i,v) for i,k in nt if (v:=overlaps(gg,k))>1e-5]
        if not switches and not guardhits:
            gmissing=gg.cut(stock).Volume()
            # Clip underneath intentional open mouth.
            tt=t.intersect(cq.Solid.makeBox(400,300,26,V(-200,-150,0)));outside=tt.cut(stock).Volume()
        else:gmissing=outside=None
        r=dict(x=x,y=y,normal_yaw=ang,switch_overlap=switches,guard_overlap=guardhits,guard_outside_stock=gmissing,cut_outside_stock=outside,**material)
        print(json.dumps(r),flush=True);rows.append(r);Path('station-screen.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()
