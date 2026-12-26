"""Rebuild original dimensional constraints, not rounded world positions.
Evidence: source full Porta John FS variables columns=6, rows=3,
key_center_to_center=19, shoulder_gap=140, middle_stagger=8, ring_stagger=4,
pinky_stagger=-10, thumb_cluster_x=5, cluster_rotate=6, thumb rotations ±8.
Right finger x=shoulder_gap/2 + col * pitch; y=row*pitch + column stagger.
The recovered thumb centers match cap-corner pivot rotations of ±8 degrees
around the lower inside 20mm cap corners. Original rounded XYZ is QC only.
"""
from dataclasses import dataclass
import math,json,pathlib
@dataclass(frozen=True)
class Layout:
    pitch: float=19
    shoulder_gap: float=140
    middle_stagger: float=8
    ring_stagger: float=4
    pinky_stagger: float=-10
    thumb_offset: float=5
    cluster_yaw: float=6
    inner_thumb_yaw: float=-8
    outer_thumb_yaw: float=8
    cap_clearance: float=20
def rotate(x,y,deg):
 a=math.radians(deg); c,s=math.cos(a),math.sin(a);return x*c-y*s,x*s+y*c
def build(p=Layout()):
    rows=[]
    order=[2,3,1,0,5,4];stagger=[0,0,p.middle_stagger,p.ring_stagger,p.pinky_stagger,p.pinky_stagger]
    def append(x,y,dyaw=0):
        x,y=rotate(x,y,p.cluster_yaw)
        rows.append(dict(x=x,y=y,rotation=p.cluster_yaw+dyaw,mirror_x=False))
    for row in [2,1,0]:
        for col in order:append(p.shoulder_gap/2+col*p.pitch,row*p.pitch+stagger[col])
    mid=p.shoulder_gap/2+p.thumb_offset; y=-p.pitch; half=p.cap_clearance/2
    for sign,dyaw in [(1,p.inner_thumb_yaw),(0,0),(-1,p.outer_thumb_yaw)]:
        x=mid+sign*p.pitch;px=x-sign*half;py=y-half
        if dyaw:
            u,v=rotate(x-px,y-py,dyaw)
            x,y1=px+u,py+v
        else: y1=y
        append(x,y1,dyaw)
    return rows
def audit(path):
    refs=json.loads(pathlib.Path(path).read_text())['right']; rows=build()
    assert len(rows)==len(refs)==21
    changes=[dict(key=i+1,dx_mm=a['x']-b['x'],dy_mm=a['y']-b['y'],angular_delta_deg=a['rotation']-b['rotation'],norm_mm=math.hypot(a['x']-b['x'],a['y']-b['y'])) for i,(a,b) in enumerate(zip(rows,refs))]
    assert all(c['norm_mm']<1e-6 and c['angular_delta_deg']==0 for c in changes), changes
    return changes
if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--audit');args=parser.parse_args()
    if args.audit:print(json.dumps(audit(args.audit),indent=2))
    else:
        right=build();print(json.dumps({'right':right,'left':[dict(k,x=-k['x'],rotation=-k['rotation']) for k in right]},indent=2))
