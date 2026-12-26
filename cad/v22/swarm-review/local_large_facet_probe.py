"""Optional real >1M-facet closed raw cuboid QA probe (not product geometry).

Generate a native analytic planar grid with exact integer vertices and outward
winding. The supplemental vector audit must pass actual raw topology; the
independent reader must stop at its documented facet limit and report unverified.
Not run in the routine CI unit job because of memory/time.
"""
import argparse
import json
from pathlib import Path
import struct
import sys
import numpy as np

from review_contract import Model, FACET_LIMIT
from validation_policy import audit_model, supplemental_pass, digest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "native-proof-ci"))
from raw_audit import audit as vector_raw


def make_grid(path, n=290):
    count=12*n*n
    assert count>FACET_LIMIT
    dtype=np.dtype([("norm","<f4",(3,)),("tri","<f4",(3,3)),("attr","<u2")])
    i,j=np.meshgrid(np.arange(n,dtype=np.float32),np.arange(n,dtype=np.float32),indexing="ij")
    i=i.ravel();j=j.ravel()
    # Basis u×v points out of the cuboid. Exact integer vertices on shared edges.
    faces=[((0,0,0),(0,0,1),(0,1,0)),((n,0,0),(0,1,0),(0,0,1)),
           ((0,0,0),(1,0,0),(0,0,1)),((0,n,0),(0,0,1),(1,0,0)),
           ((0,0,0),(0,1,0),(1,0,0)),((0,0,n),(1,0,0),(0,1,0))]
    with path.open("wb")as f:
        f.write(b"Independent facet-limit QA grid".ljust(80,b"\0")+struct.pack("<I",count))
        for origin,u,v in faces:
            p=np.array(origin,dtype=np.float32)+i[:,None]*np.array(u,dtype=np.float32)+j[:,None]*np.array(v,dtype=np.float32)
            u=np.array(u,dtype=np.float32);v=np.array(v,dtype=np.float32)
            rows=np.zeros(2*len(p),dtype=dtype);rows["norm"]=np.cross(u,v)
            rows["tri"][::2]=np.stack((p,p+u,p+u+v),axis=1)
            rows["tri"][1::2]=np.stack((p,p+u+v,p+v),axis=1);rows.tofile(f)
    return count


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path,required=True);a=ap.parse_args()
    a.out.mkdir(parents=True,exist_ok=False);p=a.out/"analytic-closed-cuboid.stl"
    count=make_grid(p);before=digest(p);raw=vector_raw(p);assert digest(p)==before;raw["input_sha256"]=before
    assert raw["triangles"]==count and supplemental_pass(raw,1)
    row=audit_model(a.out,p.name,Model("stl",1),raw)
    assert row["state"]=="unverified-facet-limit" and row["report"]["passed"] is False
    report={"scope":"Synthetic analytic high-facet QA fixture, not product geometry; actual supplemental raw pass, independent raw unverified.","raw":raw,"independent":row}
    (a.out/"probe.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2),flush=True)
