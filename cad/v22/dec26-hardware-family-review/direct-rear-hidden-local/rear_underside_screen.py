"""Fast occupancy screening of oblique tunnel access to rear underside.
Only native generated stock/tool/route geometry for collision grid.
Original bottom plates sampled separately for coverage and interference QC.
Candidates are not fit certificates until exact native checks.
"""
import numpy as np,math,json,zipfile,sys
from pathlib import Path
import cadquery as cq,vtk
from vtk.util.numpy_support import vtk_to_numpy,numpy_to_vtk,numpy_to_vtkIdTypeArray
from direct_scarf import Joint
from screen_direct import seam_point
from layout_exact import build as keys
sys.path.insert(0,str(Path('../../porta-geometry/wiring-native').resolve()))
from row_route_native import row_tools
V=cq.Vector
step=.35;origin=np.array([65.,43.,.175]);shape=(int(np.ceil(100/step)),int(np.ceil(40/step)),int(np.ceil(25/step)))
def poly(s):
    vs,ts=s.tessellate(.06,.15)
    v=np.asarray([[p.x,p.y,p.z] for p in vs],dtype=float);t=np.asarray(ts,dtype=np.int64)
    out=vtk.vtkPolyData();pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(v,deep=1));out.SetPoints(pts)
    ca=vtk.vtkCellArray();ca.SetCells(len(t),numpy_to_vtkIdTypeArray(np.column_stack((np.full(len(t),3),t)).ravel(),deep=1));out.SetPolys(ca)
    return out
def vox(s):return vox_pd(poly(s))
def vox_pd(pd):
    st=vtk.vtkPolyDataToImageStencil();st.SetInputData(pd);st.SetOutputOrigin(*origin);st.SetOutputSpacing(step,step,step);st.SetOutputWholeExtent(0,shape[0]-1,0,shape[1]-1,0,shape[2]-1);st.Update()
    m=vtk.vtkImageStencilToImage();m.SetInputConnection(st.GetOutputPort());m.SetInsideValue(1);m.SetOutsideValue(0);m.SetOutputScalarTypeToUnsignedChar();m.Update()
    return vtk_to_numpy(m.GetOutput().GetPointData().GetScalars()).reshape(shape[2],shape[1],shape[0]).astype(bool)
def near(s):
    b=s.BoundingBox();return b.xmax>=origin[0] and b.xmin<=origin[0]+shape[0]*step and b.ymax>=origin[1] and b.ymin<=origin[1]+shape[1]*step and b.zmax>=0
def query(mask,P,default=False):
    i=np.floor((P-origin)/step+.5).astype(int);valid=((i>=0)&(i<np.array(shape))).all(1)
    v=np.full(len(P),default,bool);ix=i[valid];v[valid]=mask[ix[:,2],ix[:,1],ix[:,0]];return v
def sample_profile(p,r,delta=.48):
    th=math.asin(math.sin(p.th)/p.up.z);q=r*math.cos(th);v=r*math.sin(th);k=math.tan(th);ap=v+q/k
    us=np.arange(-r+.10,r,delta);ws=np.arange(-r+.1,ap,delta)
    u,w=np.meshgrid(us,ws);m=(u*u+w*w<=r*r)|((w>=v)&(w<=ap-k*abs(u)))
    return np.column_stack((u[m],w[m]))
def cylinder_samples(r,length):
    u=np.arange(-r+.1,r,.45);v=np.arange(-r+.1,r,.45);x,y=np.meshgrid(u,v);m=x*x+y*y<=r*r;uv=np.column_stack((x[m],y[m]));return uv,np.arange(.2,length,.45)
def tube(p,origin,L,r):
    uv=sample_profile(p,r);ts=np.arange(.1,L,.4);n=np.array([p.n.x,p.n.y,p.n.z]);m=np.array([p.up.x,p.up.y,p.up.z])
    return (origin[None,None,:]+ts[:,None,None]*n+uv[None,:,0,None]*[0,1,0]+uv[None,:,1,None]*m).reshape(-1,3)
def cyl_points(p,pt,L,r):
    uv,ts=cylinder_samples(r,L);n=np.array([p.n.x,p.n.y,p.n.z]);m=np.array([p.up.x,p.up.y,p.up.z])
    return (pt[None,None,:]+ts[:,None,None]*n+uv[None,:,0,None]*[0,1,0]+uv[None,:,1,None]*m).reshape(-1,3)
def plate_pd():
    # Read-only QC from user original plate mesh, no use in generator.
    z=zipfile.ZipFile(__import__('os').environ['PORTA_REFERENCE_ARCHIVE'])
    raw=z.read('porta-john-v21/current/models/plate-3-original-review.stl')
    dt=np.dtype([('normal','<f4',3),('verts','<f4',(3,3)),('attr','<u2')]);tri=np.frombuffer(raw[84:],dt)['verts']
    v,ix=np.unique(tri.reshape(-1,3),axis=0,return_inverse=True)
    out=vtk.vtkPolyData();pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(v.astype(float),deep=1));out.SetPoints(pts)
    ca=vtk.vtkCellArray();t=ix.reshape(-1,3);ca.SetCells(len(t),numpy_to_vtkIdTypeArray(np.column_stack((np.full(len(t),3),t)).ravel(),deep=1));out.SetPolys(ca);return out
def contained(pd,P):
    pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(np.asarray(P,dtype=float)));pu=vtk.vtkPolyData();pu.SetPoints(pts)
    sel=vtk.vtkSelectEnclosedPoints();sel.SetInputData(pu);sel.SetSurfaceData(pd);sel.SetTolerance(1e-6);sel.Update();return vtk_to_numpy(sel.GetOutput().GetPointData().GetArray('SelectedPoints')).astype(bool)
def main():
    st=vox(cq.importers.importStep('../../porta-geometry/deliver/native-outer-stock.step').val());print('stock ready',st.sum(),flush=True)
    neg=cq.importers.importStep('../../negative-refinement/v9-final-checkpoint/negative-0.05.step').val();km=np.zeros_like(st);pd=poly(neg)
    print('negative native mesh ready',pd.GetNumberOfCells(),flush=True)
    for i,k in enumerate(keys()):
        if k['y']+22<43 or k['y']-22>83 or k['x']+22<65 or k['x']-22>165:continue
        tf=vtk.vtkTransform();tf.Translate(k['x'],k['y'],0);tf.RotateZ(k['rotation']);f=vtk.vtkTransformPolyDataFilter();f.SetTransform(tf);f.SetInputData(pd);f.Update();km|=vox_pd(f.GetOutput())
        print('key voxel',i+1,flush=True)
    print('key grid',km.sum(),flush=True)
    wm=np.zeros_like(st)
    for row in [2,1,0]:
        t,b=row_tools(row,radius=1.8)
        for s in [t]+[a for i,c,a in b]:
            if near(s):wm|=vox(s)
    print('wire grid',wm.sum(),flush=True);np.savez_compressed('underside-grid-cache.npz',stock=st,key=km,wire=wm)
    rows=[]
    for z in [10,12,13,14,15]:
      for y in [68.8,70,71.5,72.5]:
        x,y,a=seam_point(y)
        for head in ['side','center']:
          for tilt in [-50,-40,-30,-20,-10,0,10,20,30,40,50]:
            ang=a+tilt+(180 if head=='center' else 0);p=Joint(z_cross=z,shaft_r=2.5,access_r=4.1,peak_x_shift=3.2)
            n=np.array([p.n.x,p.n.y,p.n.z]);seat=np.array([p.seat.x,0,p.seat.z]);ins=np.array([p.insert_face.x,0,p.insert_face.z]);L=(seat[2]+5)/n[2]
            # complete angled teardrop access channel; not broad bottom-open tent.
            H=tube(p,seat-n*L,L,p.access_r);S=tube(p,seat-.05*n,p.grip+.15,p.shaft_r);I=tube(p,ins-.05*n,p.pilot_length+.05,p.pilot_r)
            guard=cyl_points(p,ins,p.insert_len,p.insert_od/2+p.wall)
            bearing=cyl_points(p,seat,.8,p.head_r+.6)
            rad=math.radians(ang);R=np.array([[math.cos(rad),-math.sin(rad),0],[math.sin(rad),math.cos(rad),0],[0,0,1]])
            tf=lambda P:P@R.T+[x,y,0]
            allp=tf(np.concatenate((H,S,I)));fp=allp[allp[:,2]>=0]
            gp=tf(guard);bp=tf(bearing);crossp=fp[(fp[:,2]<.4)]
            if len(crossp)==0:continue
            kn=int(query(km,fp).sum());wn=int(query(wm,fp).sum());kg=int(query(km,gp).sum()+query(km,bp).sum());wg=int(query(wm,gp).sum()+query(wm,bp).sum())
            so=int((~query(st,fp,False)).sum());go=int((~query(st,gp,False)).sum()+(~query(st,bp,False)).sum())
            score=kn+2*wn+3*(kg+wg+go)+so
            rows.append(dict(x=x,y=y,z=z,head=head,yaw=ang,rel_yaw=tilt,score=score,tool_samples=kn,wire_samples=wn,guard_key_samples=kg,guard_wire_samples=wg,stock_outside_samples=so,guard_stock_outside_samples=go,mouth_center=list(crossp.mean(0)),mouth_min=list(crossp.min(0)),mouth_max=list(crossp.max(0))))
    rows.sort(key=lambda x:x['score']);pd=plate_pd()
    for d in rows[:25]:
        # coarse plate footprint coverage using a uniform projected bounding rectangle.
        lo=np.array(d['mouth_min']);hi=np.array(d['mouth_max']);xs=np.linspace(lo[0],hi[0],9);ys=np.linspace(lo[1],hi[1],9)
        pts=np.array([[x,y,-1.5] for x in xs for y in ys]);d['plate_approx_coverage_pct']=float(contained(pd,pts).mean()*100)
        print(json.dumps(d),flush=True)
    Path('rear-underside-grid-screen.json').write_text(json.dumps(rows[:50],indent=2))
if __name__=='__main__':main()
