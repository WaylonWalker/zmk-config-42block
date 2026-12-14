import os, sys, json, time, re
import numpy as np, trimesh, cadquery as cq
from OCP.STEPControl import STEPControl_Reader
from OCP.IFSelect import IFSelect_RetDone
from pathlib import Path
P=Path('/mnt/data'); O=P/'porta-v7'; report=[]

def transfer(name, selected=None):
    r=STEPControl_Reader(); assert r.ReadFile(str(P/(name+'.step')))==IFSelect_RetDone
    print(name, 'roots',r.NbRootsForTransfer(),flush=True)
    for i in range(1,r.NbRootsForTransfer()+1):
        label=r.RootForTransfer(i).Formation().OfProduct().Name().ToCString()
        if selected is not None and label not in selected: continue
        if not r.TransferRoot(i): print('failed root',i,flush=True);continue
        s=cq.Shape.cast(r.Shape(r.NbShapes()))
        for j,solid in enumerate(s.Solids()): yield i,j,label,solid

def mesh(s, name, source, label, defl=.045,ang=.28):
    t=time.time(); vs,fs=s.tessellate(defl,ang); m=trimesh.Trimesh(vertices=np.array([v.toTuple() for v in vs]),faces=np.array(fs),process=True); m.remove_unreferenced_vertices()
    # Do not fill gaps or otherwise alter source geometry; only merge coincident tessellation vertices.
    m.export(O/'assets'/f'{name}.stl'); rec=dict(name=name,source=source,step_label=label,triangles=len(m.faces),bounds_mm=m.bounds.tolist(),volume_mm3=float(m.volume),watertight=bool(m.is_watertight),winding=bool(m.is_winding_consistent),under_sculta_face_budget=len(m.faces)<=200000)
    report.append(rec); (O/'generated'/'inventory.json').write_text(json.dumps(report,indent=2)); print(name,rec,'sec',time.time()-t,flush=True);return m

for source in ['battery-tool','capsander','mx-cap-non-print','mx-cap-saddle-non-print','reset-button-holder']:
    for i,j,label,s in transfer(source):
        name=source if source!='battery-tool' else f'battery-tool-solid-{i}-{j+1}'
        mesh(s,name,source,label,.025,.20)
# actual updated STEP plates and all bodies; large source geometry uses a relaxed but explicit tolerance
for i,j,label,s in transfer('porta-john-hotswap-with-plate'):
    name='v7-'+re.sub(r'[^a-z0-9]+','-',label.lower()).strip('-')
    if j: name+=f'-{j+1}'
    mesh(s,name,'porta-john-hotswap-with-plate',label,.04,.35)
# capboard is kept as separate model; tessellate with looser tolerance to avoid import ceiling
for i,j,label,s in transfer('110-capboard'):
    mesh(s,'110-capboard' if not j else f'110-capboard-{j+1}','110-capboard',label,.08,.4)
print('DONE',flush=True)
