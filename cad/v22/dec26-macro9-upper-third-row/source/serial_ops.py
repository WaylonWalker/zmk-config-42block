"""Explicit deterministic OpenCascade boolean execution, no tolerance changes."""
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut,BRepAlgoAPI_Fuse,BRepAlgoAPI_Common
def fuse(a,*b):
    return a._bool_op((a,),b,BRepAlgoAPI_Fuse(),parallel=False)
def cut(a,*b):
    return a._bool_op((a,),b,BRepAlgoAPI_Cut(),parallel=False)
def intersect(a,*b):
    return a._bool_op((a,),b,BRepAlgoAPI_Common(),parallel=False)
