"""Local native underside-open power raceway candidate after actual assembled
wire witness found material around reset bypass and front switch rise.
Never uses a mesh or original donor as a cutter; independent 45deg prismatic
or ruled swept native profiles. Actual case integration is separately gated.
"""
from pathlib import Path
import sys,json,math,numpy as np,cadquery as cq
sys.path[:0]=['.'];from narrow_merged import valid,overlap,bbox,intersect,cut,roof_prism,mounts,Narrow,cylinder
from full_depth_routing import path
V=cq.Vector
def roof_sweep(points,radius,width,depth):
 w=path(points,radius);d=V(*points[1])-V(*points[0]);d=d.normalized();n=V(-d.y,d.x,0);a=V(*points[0]);half=width/2;rise=depth-half
 p=[a-n*half+V(0,0,-.1),a+n*half+V(0,0,-.1),a+n*half+V(0,0,rise),a+V(0,0,depth),a-n*half+V(0,0,rise)]
 return valid(cq.Solid.sweep(cq.Wire.makePolygon(p,close=True),[],w,makeSolid=True,isFrenet=False),'native continuous peaked wire raceway')
def switch_ramp():
 # Low source channel joins upper source switch cavity. 45deg roof cross
 # section with longitudinal incline and constant high section. No hidden
 # flat ceiling or enclosed pockets; body cavity endpoints remain source.
 def section(x,y,w,h):
  k=w/2;return cq.Wire.makePolygon([V(x,y-k,-.1),V(x,y+k,-.1),V(x,y+k,h-k),V(x,y,h),V(x,y-k,h-k)],close=True)
 ss=[(22.5,-75.5,3.2,2.2),(27.5,-75.4,3.2,5.9),(31.5,-76.5,3.2,5.9)]
 parts=[valid(cq.Solid.makeLoft([section(*a),section(*b)],ruled=True),'native switch ramp segment')for a,b in zip(ss,ss[1:])]
 return valid(parts[0].fuse(parts[1]).clean(),'native switch ramp')
def build():
 b=roof_sweep([(-15,-75.5,0),(-11,-75.5,0),(-8.5,-73.5,0),(1.5,-73.5,0),(5.5,-75.5,0),(10,-75.5,0)],2.5,2.5,2.0)
 e=roof_sweep([(-10.45,-67.8,0),(-10.45,-71.2,0),(-7.5,-73.0,0),(-4.5,-73.0,0)],2.0,2.0,2.5)
 r=switch_ramp();return {'reset-bypass':b,'battery-positive-exit':e,'switch-rise':r}
