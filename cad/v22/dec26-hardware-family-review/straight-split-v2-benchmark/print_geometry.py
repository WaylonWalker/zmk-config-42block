"""Geometric support-free screen, not printer/slicer certification.
Z=0 is the build plane (original housing orientation). Downward-face normal angle
screen marks overhangs beyond 45 deg from vertical and horizontally facing roofs.
No modifications or repairs to the STL.
"""
import json,numpy as np,struct,sys
from pathlib import Path
p=Path(sys.argv[1]);data=p.read_bytes();n=struct.unpack_from('<I',data,80)[0];assert len(data)==84+50*n
t=np.frombuffer(data[84:],dtype=[('n','<f4',(3,)),('p','<f4',(3,3)),('a','<u2')])['p'].astype('f8')
v=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);area=np.linalg.norm(v,axis=1)/2
n_z=np.divide(v[:,2],2*area,out=np.zeros_like(area),where=area>1e-12);base=t[:,:,2].max(axis=1)<1e-6
d=~base & (n_z<-1e-5);deg=np.rad2deg(np.arcsin(np.clip(-n_z,0,1)));bad=d&(deg>45.1);roof=d&(deg>89)
report={'source':p.name,'method':'raw STL triangle normal inclines from original vertical; exclude exact Z=0 floor; no slicing or hardware print','base_mm2':float(area[base].sum()),'downward_above_floor_mm2':float(area[d].sum()),'downward_beyond_45_1_deg_mm2':float(area[bad].sum()),'downward_near_horizontal_roof_mm2':float(area[roof].sum()),'maximum_downward_angle_from_vertical_deg':float(deg[d].max()) if d.any() else 0.,'worst_triangle_xyz':t[np.where(d)[0][deg[d].argmax()]].tolist() if d.any() else None,'slicer':'not available in environment'}
print(report)
Path(sys.argv[2]).write_text(json.dumps(report,indent=2))
