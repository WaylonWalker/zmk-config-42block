"""Actual original STL depth raster in caller-selected native label plane.
False-color surface height; absolutely no projected font, mesh modification,
or simulated label. Hash checked against standalone native audit.
"""
import argparse,json,hashlib
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
DT=np.dtype([('n','<f4',(3,)),('p','<f4',(3,3)),('attr','<u2')])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    a=argparse.ArgumentParser();a.add_argument('--stl',type=Path,required=True);a.add_argument('--audit',type=Path,required=True);a.add_argument('--out',type=Path,required=True);u=a.parse_args()
    record=json.loads(u.audit.read_text());assert record['status']=='native_verified' and record['raw']['passed'] and record['raw']['sha256']==sha(u.stl)
    spec=record['placement'];origin=np.array(spec['origin']);n=np.array(spec['normal']);x=np.array(spec['x_dir']);y=np.cross(n,x)
    mesh=np.fromfile(u.stl,dtype=DT,offset=84);tri=mesh['p'].astype(float)-origin
    xx=tri@x;yy=tri@y;zz=tri@n
    lo=np.array([xx.min(),yy.min()]);hi=np.array([xx.max(),yy.max()]);center=(lo+hi)/2
    W,H=1500,860;scale=min((W-120)/(hi[0]-lo[0]),(H-210)/(hi[1]-lo[1]))
    viewport=np.stack(((xx-center[0])*scale+W/2,(center[1]-yy)*scale+H/2+40,zz),axis=-1)
    depth=np.full((H,W),-np.inf);normals=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);normals/=np.linalg.norm(normals,axis=1)[:,None]
    shades=np.full((H,W),0.,float)
    for t,normal in zip(viewport,normals):
        x0,y0=np.maximum(0,np.floor(t[:,:2].min(0)).astype(int));x1,y1=np.minimum([W-1,H-1],np.ceil(t[:,:2].max(0)).astype(int))
        if x1<x0 or y1<y0:continue
        xa,ya,za=t[0];xb,yb,zb=t[1];xc,yc,zc=t[2];d=(yb-yc)*(xa-xc)+(xc-xb)*(ya-yc)
        if abs(d)<1e-12:continue
        yy,xx=np.mgrid[y0:y1+1,x0:x1+1];xx=xx+.5;yy=yy+.5
        a=((yb-yc)*(xx-xc)+(xc-xb)*(yy-yc))/d;b=((yc-ya)*(xx-xc)+(xa-xc)*(yy-yc))/d;c=1-a-b
        z=a*za+b*zb+c*zc;v=depth[y0:y1+1,x0:x1+1];m=(a>=0)&(b>=0)&(c>=0)&(z>v);v[m]=z[m]
        shades[y0:y1+1,x0:x1+1][m]=max(.35,normal@n)
    image=np.zeros((H,W,3),np.uint8);image[:]=[20,25,34]
    present=np.isfinite(depth);z=depth[present]
    # Technical false-color: dark recessed material, light positive embossed
    # surface, unchanged selected plane mid-grey. Actual triangle depth only.
    k=np.clip(z/spec['depth_mm'],-1,1)
    base=np.array([168.,187.,197.]);dark=np.array([35.,48.,62.]);bright=np.array([234.,240.,218.])
    colors=np.where(k[:,None]<0,base[None,:]+(-k[:,None])*(dark-base)[None,:],base[None,:]+k[:,None]*(bright-base)[None,:])
    image[present]=np.clip(colors*(.70+.30*shades[present][:,None]),0,255).astype(np.uint8)
    im=Image.fromarray(image);d=ImageDraw.Draw(im);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',31);small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',21)
    d.text((30,20),f'{record["part_number"]} {record["revision"]} / NATIVE LABEL DEPTH PROOF',font=font,fill=(238,242,246))
    d.text((30,65),f'Original independent raw STL • selected face normal • {spec["mode"]} {spec["depth_mm"]:.2f} mm • false-color surface depth',font=small,fill=(158,173,190))
    d.text((30,H-55),'Geometry-derived label, no text overlay; physical printing not certified.',font=small,fill=(158,173,190));im.save(u.out)
if __name__=='__main__':main()
