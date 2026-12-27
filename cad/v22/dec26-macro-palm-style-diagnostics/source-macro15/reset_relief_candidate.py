"""Local native support-intent reset wiring raceway candidate. Native 45°
peaked roof sections connect the source top-open reset holder to the lower
side of actual nRF sled; no reference geometry and no case mutation here.
"""
from pathlib import Path
import sys,json,cadquery as cq
sys.path[:0]=['.'];from narrow_merged import *
V=cq.Vector
def tool():
 def wire(x,y,w,h):
  k=w/2;return cq.Wire.makePolygon([V(x,y-k,-.1),V(x,y+k,-.1),V(x,y+k,h-k),V(x,y,h),V(x,y-k,h-k)],close=True)
 ss=[(-22,-80.5,4.4,2.5),(-19.5,-80.5,4.4,2.5),(-16,-80.5,4.4,5.5),(-10,-80.5,4.4,11.2),(-5,-80.5,4.4,11.2)]
 pp=[valid(cq.Solid.makeLoft([wire(*a),wire(*b)],ruled=True),'native ramp section')for a,b in zip(ss,ss[1:])];return valid(pp[0].fuse(*pp[1:]).clean(),'native reset 45 roof ramp')
