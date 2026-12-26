"""Conservative geometric orientation diagnostic. Not a support-free guarantee.
Counts downward face area away from the chosen bed plane; no slicer, material,
bridge-path, perimeter support, speed, cooling, or extrusion simulation.
"""
import struct,numpy as np
from pathlib import Path
def audit(path):
    data=Path(path).read_bytes()
    n=struct.unpack_from("<I",data,80)[0]
    if len(data)!=84+50*n: raise ValueError("Expected binary STL")
    stl=np.dtype([("normal","<f4",(3,)),("v","<f4",(3,3)),("attr","<u2")])
    verts=np.frombuffer(data,offset=84,count=n,dtype=stl)["v"].astype(float)
    cross=np.cross(verts[:,1]-verts[:,0],verts[:,2]-verts[:,0])
    double=np.linalg.norm(cross,axis=1);area=double/2
    znormal=np.divide(cross[:,2],double,out=np.zeros_like(double),where=double>0)
    z=verts[:,:,2];bed=float(z.min())
    off_bed=z.max(axis=1)>bed+.05
    risk=off_bed & (znormal<-2**-.5)
    flat=off_bed & (znormal<-.99)
    low=off_bed & (znormal<-.001)
    def subset(mask):
        ids=np.where(mask)[0]
        return {"triangles":int(len(ids)),"area_mm2":float(area[ids].sum()),
                "z_range_mm":[float(z[ids].min()),float(z[ids].max())] if len(ids) else None}
    return {"orientation":"Z+ up, STL base at minimum Z","bed_z_mm":bed,
            "downward_faces_away_from_bed":subset(low),"downward_steeper_than_45deg_from_vertical":subset(risk),
            "near_horizontal_downward_faces":subset(flat),
            "status":"REQUIRES_SLICER_BRIDGE_AND_PHYSICAL_PROOF",
            "limits":"Counts potentially unsupported downward surface area only. Some are designed bridges; no bridge span or support eligibility established. Empty risk count is not certification."}
