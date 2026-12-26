"""Offline actual untouched binary STL proof with per-pixel z buffer.
No text or geometry overlays; caption outside actual raster. Use independent audit.
"""
import argparse,json,hashlib,math
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
DT=np.dtype([('norm','<f4',(3,)),('p','<f4',(3,3)),('attr','<u2')])
COLORS={'cap-with-inlay-recess':(65,77,99),'ivory':(233,225,199),'teal':(31,194,173),'amber':(247,171,59)}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    a=argparse.ArgumentParser();a.add_argument('--source',type=Path,nargs='+',required=True);a.add_argument('--audit',type=Path,required=True);a.add_argument('--out',type=Path,required=True);u=a.parse_args()
    data=json.loads(u.audit.read_text());rows=data['positions'];assert rows
    mapping={p['position']:p for p in json.loads(Path(__file__).with_name('legends-map.json').read_text())['entries']}
    w,h=1200,820;image=np.zeros((h,w,3),np.uint8);image[:]=[24,29,39];depth=np.full((h,w),-np.inf)
    cols=min(4,len(rows));nrows=math.ceil(len(rows)/cols);pitch=23
    scale=min((w-120)/(cols*pitch),(h-150)/(nrows*pitch))
    camera=np.array([.17,-.36,.917]);camera/=np.linalg.norm(camera)
    right=np.cross([0,1,0],camera);right/=np.linalg.norm(right);up=np.cross(camera,right)
    light=np.array([-.35,-.45,.82]);light/=np.linalg.norm(light)
    for j,q in enumerate(rows):
        i=q['position'];m=mapping[i];folder=[p/f'{i:02}-{m["hand"]}-{m["cad_key"]:02}'for p in u.source];folder=[p for p in folder if p.is_dir()];assert len(folder)==1;folder=folder[0]
        cx=w/2+(j%cols-(cols-1)/2)*pitch*scale;cy=h/2+((j//cols)-(nrows-1)/2)*pitch*scale+25
        for row in q['raw']:
            p=folder/row['file'];assert row['independent']['passed'] and sha(p)==row['independent']['sha256']
            mesh=np.fromfile(p,dtype=DT,offset=84);tri=mesh['p'].astype(float)
            color=np.array(next(c for n,c in COLORS.items() if p.stem.startswith(n)),float)
            normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);normal/=np.linalg.norm(normal,axis=1)[:,None]
            # Geometry actual positions and normals. No painter order, no pixel overwrite without depth.
            v=np.stack((tri@right*scale+cx,-tri@up*scale+cy,tri@camera),axis=-1)
            rgb=np.clip(color[None,:]*(.60+.40*np.maximum(0,normal@light))[:,None],0,255).astype(np.uint8)
            for t,c in zip(v,rgb):
                if t[:,2].max()<-2:continue
                x0,y0=np.maximum(0,np.floor(t[:,:2].min(axis=0)).astype(int));x1,y1=np.minimum([w-1,h-1],np.ceil(t[:,:2].max(axis=0)).astype(int))
                if x1<x0 or y1<y0:continue
                yy,xx=np.mgrid[y0:y1+1,x0:x1+1];xx=xx+.5;yy=yy+.5
                xa,ya,za=t[0];xb,yb,zb=t[1];xc,yc,zc=t[2]
                den=(yb-yc)*(xa-xc)+(xc-xb)*(ya-yc)
                if abs(den)<1e-12:continue
                aa=((yb-yc)*(xx-xc)+(xc-xb)*(yy-yc))/den;bb=((yc-ya)*(xx-xc)+(xa-xc)*(yy-yc))/den;cc=1-aa-bb
                z=aa*za+bb*zb+cc*zc;d=depth[y0:y1+1,x0:x1+1];mask=(aa>=0)&(bb>=0)&(cc>=0)&(z>d)
                d[mask]=z[mask];image[y0:y1+1,x0:x1+1][mask]=c
    im=Image.fromarray(image);d=ImageDraw.Draw(im)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',28);small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
    d.text((30,18),f'PORTA JOHN / ACTUAL NATIVE JOST ICONS / {len(rows)} KEY PROOF',font=font,fill=(237,240,244))
    d.text((30,56),'Independent hash-verified original native mesh raster • not a physical print certificate',font=small,fill=(164,176,190))
    im.save(u.out)
if __name__=='__main__':main()
