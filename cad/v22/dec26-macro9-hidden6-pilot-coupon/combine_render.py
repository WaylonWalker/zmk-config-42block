"""Combined raw STL placement and native CAD-derived guide for the diagnostic pair.
No mesh reprocessing or production geometry. Brass/fastener envelopes illustrative.
"""
import sys,struct,json,hashlib,math
from pathlib import Path
import numpy as np
import cadquery as cq
from cadquery import Vector as V
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.collections import PolyCollection
from matplotlib.colors import to_rgb
P=Path(sys.argv[1]);source=Path(sys.argv[2]);sys.path.insert(0,str(source))
from raw_mesh_audit_vector import audit
from door_m4 import Hardware,Battery,screw
from dataclasses import replace
A=json.loads((P/'audit.json').read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def parse(p):
 b=p.read_bytes();n=struct.unpack_from('<I',b,80)[0];assert len(b)==84+50*n
 return [struct.unpack_from('<12fH',b,84+50*i)for i in range(n)],b
def bounds(t):
 v=np.array([tuple(a[i:i+3])for a in t for i in (3,6,9)]);return v.min(0),v.max(0)
names=['TMK-H6L-R01','TMK-H6U-R01'];l,u=[P/(n+'.stl')for n in names]
for n,p in zip(names,[l,u]):assert sha(p)==A['coupon_exports'][n]['stl_sha256']
lower,lb=parse(l);upper,ub=parse(u);offset=(40,0,0)
translated=[r[:3]+tuple(r[i+k]+offset[k]for i in (3,6,9)for k in range(3))+r[12:]for r in upper]
plate=P/'TMK-H6L-H6U-R01-print-plate.stl'
plate.write_bytes(b'TMK H6 isolated structural calibration, two shells'.ljust(80,b' ')+struct.pack('<I',len(lower)+len(translated))+lb[84:]+b''.join(struct.pack('<12fH',*r)for r in translated))
actual,_=parse(plate);assert actual[:len(lower)]==lower
assert all(x[:3]==y[:3]for x,y in zip(actual[len(lower):],upper))
lo,hi=bounds(actual);lmin,lmax=bounds(lower);umin,umax=bounds(actual[len(lower):]);gap=umin[0]-lmax[0]
r=audit(plate);assert r['connected_components']==2 and all(r[k]==0 for k in ['degenerate','boundary_edges','nonmanifold_edges','winding_conflict_edges']) and r['mesh_signed_volume_mm3']>0
assert gap>8 and max(hi[:2]-lo[:2])<256 and abs(lo[2])<1e-6
report=dict(combined_sha256=sha(plate),lower_stl_sha256=sha(l),upper_stl_sha256=sha(u),lower_original_triangle_bytes_unchanged=True,upper_normals_unchanged=True,upper_translation_mm=offset,gap_mm=float(gap),bounds_mm=[lo.tolist(),hi.tolist()],raw=r,expected_two_shell_pass=True)
(P/'print-plate-audit.json').write_text(json.dumps(report,indent=2));print(report,flush=True)
# Native BRep evidence; no generated image.
L,U=[cq.importers.importStep(str(P/(n+'.step'))).val()for n in names]
I=cq.Solid.makeCylinder(3.005,6,V(0,0,11)).cut(cq.Solid.makeCylinder(2.,6.2,V(0,0,10.9))) # illustrative envelope; not exact thread
b=Battery();S=screw(b,replace(Hardware(),seat_z=7.)).translate((0,-b.screw_y,0))
fig=plt.figure(figsize=(10,12),facecolor='#eef3f8');ink='#233c52';muted='#51667b';red='#bc4832';blue='#4c83b2';gold='#e4b34a';brass='#ba8126'
def mesh(ax,items):
 polys=[];colors=[]
 for q,c in items:
  vs,ts=q.tessellate(.06,.13);v=np.array([a.toTuple()for a in vs]);poly=v[np.array(ts)]
  n=np.cross(poly[:,1]-poly[:,0],poly[:,2]-poly[:,0]);n/=np.maximum(1e-12,np.linalg.norm(n,axis=1))[:,None]
  shade=.60+.40*np.clip(n@np.array([.42,-.47,.775]),0,1)
  polys.extend(poly);colors.extend(np.clip(np.array(to_rgb(c))*shade[:,None],0,1))
 ax.add_collection3d(Poly3DCollection(polys,facecolors=colors,edgecolors='none'))
def ax3d(rect,items,limits,elev=35,az=-60):
 ax=fig.add_axes(rect,projection='3d');mesh(ax,items);ax.set(xlim=limits[0],ylim=limits[1],zlim=limits[2]);ax.set_box_aspect([b-a for a,b in limits]);ax.view_init(elev=elev,azim=az);ax.set_axis_off();ax.set_facecolor('#eef3f8');return ax
fig.text(.05,.964,'Hidden M4 station  ·  6mm insert test',fontsize=23,fontweight='bold',color=ink)
fig.text(.05,.932,'TMK-H6L / H6U R01 · structural coupon only, not the angled alignment coupon',fontsize=12,color=muted)
# actual flip upper so bore mouth faces upward at z18
flipped=U.rotate((0,0,0),(1,0,0),180).translate((0,0,29))
br=I.rotate((0,0,0),(1,0,0),180).translate((0,0,29+8))
ax=ax3d([.015,.65,.49,.27],[(flipped,gold),(br,brass)],[(-17,17),(-16,16),(0,32)])
ax.quiver(0,0,30,0,0,-4,color=red,linewidth=3,arrow_length_ratio=.3)
fig.text(.53,.88,'01 · FLIP UPPER',fontsize=18,fontweight='bold',color=ink)
fig.text(.53,.84,'Open pilot faces up.\nSet actual M4 × 6mm insert\nsquare along vertical bore.\nTop of insert at seam face.\nDo not drive it past that face.',fontsize=13,color=muted,va='top',linespacing=1.5)
fig.text(.53,.68,'Brass cylinder is illustrative,\nnot an exact threaded model.',fontsize=11,color=muted,va='top')
fig.add_artist(plt.Line2D([.05,.95],[.64,.64],transform=fig.transFigure,color='#bcccdc',lw=1))
# actual xz center section of both CAD solids, source hardware envelope depicted separately
ax=fig.add_axes([.065,.305,.43,.31]);ax.set_facecolor('#ffffff')
wire=cq.Wire.makePolygon([V(x,0,z)for x,z in [(-18,-1),(18,-1),(18,30),(-18,30),(-18,-1)]])
F=cq.Face.makeFromWires(wire)
def section_poly(q,col):
 fs=q.intersect(F).Faces()
 polys=[]
 for f in fs:
  vs,ts=f.tessellate(.025,.1);v=np.array([(a.x,a.z)for a in vs]);polys.extend(v[np.array(ts)])
 ax.add_collection(PolyCollection(polys,facecolors=col,edgecolors='none'))
section_poly(L,blue);section_poly(U,gold);section_poly(I,brass);section_poly(S,'#4e5965')
ax.axhline(11,color=red,linestyle='--',lw=1)
ax.annotate('Seam  Z11',xy=(7,11),xytext=(8,10),fontsize=10,color=red)
ax.annotate('6 mm insert',xy=(3,16),xytext=(6,18.3),fontsize=10,color=ink,arrowprops=dict(arrowstyle='-',color=ink))
ax.annotate('M4×8 tip',xy=(0,15),xytext=(-13,17),fontsize=10,color=ink,arrowprops=dict(arrowstyle='-',color=ink))
ax.annotate('Flat head seat',xy=(3.5,7),xytext=(6,4.5),fontsize=10,color=ink,arrowprops=dict(arrowstyle='-',color=ink))
ax.annotate('45° roof',xy=(1.3,19),xytext=(5,22),fontsize=10,color=ink,arrowprops=dict(arrowstyle='-',color=ink))
ax.set(xlim=(-18,18),ylim=(-1,30));ax.set_aspect('equal');ax.set_xticks([]);ax.set_yticks([])
for s in ax.spines.values():s.set_visible(False)
fig.text(.53,.56,'02 · COOL, THEN JOIN',fontsize=18,fontweight='bold',color=ink)
fig.text(.53,.522,'Upper has 6mm insert depth\nplus 0.5mm straight relief.\nThe same M4 × 8 screw seats\nflat at Z7; tip stops at Z15.\nNominal thread engagement: 4mm.',fontsize=13,color=muted,va='top',linespacing=1.5)
fig.text(.53,.37,'Hand-start and tighten gently.\nDo not use longer screws or\nforce the insert deeper.\nSection from actual native CAD.',fontsize=12,color=muted,va='top',linespacing=1.4)
fig.add_artist(plt.Line2D([.05,.95],[.293,.293],transform=fig.transFigure,color='#bcccdc',lw=1))
ax=ax3d([.02,.07,.48,.21],[(L,blue),(U.translate((0,0,-11)).translate((40,0,0)),gold)],[(-16,54),(-20,20),(0,18)],40,-70)
fig.text(.53,.24,'03 · PRINT FLAT AS SUPPLIED',fontsize=17,fontweight='bold',color=ink)
fig.text(.53,.202,'Two separate shells, 10mm gap.\nStart normal 0.2mm / 3+ walls.\nPreview bore roofs and flat seat.\nNo battery, no power, no load test\nuntil fit is confirmed.',fontsize=12.5,color=muted,va='top',linespacing=1.4)
fig.text(.05,.035,'Isolated structural station proof only. Five service stations remain original 4mm; final Macro9 assembly and heat-setting are unqualified.',fontsize=10,color=muted)
fig.savefig(P/'TMK-H6-structural-coupon-guide.png',dpi=180,facecolor=fig.get_facecolor())
