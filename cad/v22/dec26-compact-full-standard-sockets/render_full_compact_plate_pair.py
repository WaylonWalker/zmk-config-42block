"""Actual generated compact native case/standard plate/standard flush door pair.
Exploded display coordinates only, not claimed complete production assembly.
"""
from pathlib import Path
import numpy as np,matplotlib,cadquery as cq
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from broad_m4 import Plate,M4,centers,load
from service_aperture import Service
from dataclasses import replace
from m4_shcs import positive
C=Path('full-fit');D=Path('../center-door-standard-recess/out');parts=[]
def read_stl(p,shift=(0,0,0)):
 t=np.frombuffer(Path(p).read_bytes(),offset=84,dtype=[('n','<f4',(3,)),('p','<f4',(3,3)),('a','<u2')])['p'].astype(np.float32);return t+np.array(shift,dtype=np.float32)[None,None,:]
def tess(s):
 v,f=s.tessellate(.35,.2);a=np.array([k.toTuple() for k in v],dtype=np.float32);return a[np.array(f)]
for h in ['left','center','right']:parts.append((h,read_stl(C/'rim-equivalence/center-native-source-equivalent-RAW.stl' if h=='center' else C/f'{h}-native-M4-socket-RAW.stl'),np.array([.69,.56,.38]) if h=='center' else np.array([.36,.57,.65]),0.))
for i in (0,1):parts.append(('plate'+str(i),read_stl(f'out/plate-{i}-M4-service-upright.stl',(0,0,-3)),np.array([.43,.48,.55]),-100.))
parts.append(('door',tess(load(str(D/'door-standard-world.step'))),np.array([.85,.61,.27]),-145.))
p=M4();q=replace(Plate(),split_x=Plate().split_x+Service().plate_split_shift_mm);sc=positive()
for x,y in centers(q):parts.append(('M4',tess(sc.translate((x,y,p.screw_seat))),np.array([.83,.84,.86]),-118.))
parts.append(('battery screw',tess(load(str(D/'door-standard-seated-screw-world.step'))),np.array([.83,.84,.86]),-160.))
fig,ax=plt.subplots(figsize=(14,13),facecolor='#f4f3ef');fig.suptitle('PORTA JOHN / Compact 36 • native case and service plates',fontsize=22,fontweight='bold',color='#1d2930',y=.97)
# Isometric screen basis showing actual underside access; exploded z separates components.
angle=np.deg2rad(40);yaw=np.deg2rad(15);right=np.array([np.cos(yaw),np.sin(yaw),0.]);view=np.array([np.sin(yaw)*np.sin(angle),-np.cos(yaw)*np.sin(angle),-np.cos(angle)]);up=np.cross(view,right);up/=np.linalg.norm(up);light=np.array([-.3,-.45,-.84]);pol=[];dep=[];cols=[]
for name,t,b,zshift in parts:
 t=t.copy();t[:,:,2]+=zshift;n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);n=np.divide(n,np.linalg.norm(n,axis=1)[:,None],out=np.zeros_like(n),where=np.linalg.norm(n,axis=1)[:,None]>1e-12);keep=n@view>1e-6;t=t[keep];n=n[keep];pol.append(np.stack([t@right,t@up],axis=-1));dep.append((t@view).mean(axis=1));shade=.58+.38*np.clip(n@light,0,1);cols.append(np.clip(b[None,:]*shade[:,None],0,1))
pol=np.concatenate(pol);dep=np.concatenate(dep);cols=np.concatenate(cols);idx=np.argsort(dep);ax.add_collection(PolyCollection(pol[idx],facecolors=cols[idx],edgecolors='none',antialiased=False,rasterized=True));ax.autoscale();ax.set_aspect('equal');ax.axis('off');fig.text(.5,.075,'Actual native three body parts, two standard M4 service plates, 2mm flush battery door and common M4×8 cap screws',ha='center',fontsize=11,color='#344e60',fontweight='bold');fig.text(.5,.045,'Exploded engineering candidate only • 289mm • assembly rear scarf, complete wire routes and controller pending',ha='center',fontsize=10,color='#655f56');fig.tight_layout(rect=(.06,.12,.94,.91));fig.savefig('porta-john-compact-standard-native-exploded.png',dpi=185,bbox_inches='tight',facecolor=fig.get_facecolor())
