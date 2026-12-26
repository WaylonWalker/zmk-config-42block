"""Preferred 289mm joined36 actual proof, 16.5mm inward per hand."""
from family import *
from family_proof import main
PRESETS['narrow36']=replace(PRESETS['narrow36'],outward_offset_mm=-16.5)
if __name__=='__main__':
 main('narrow36',out_root='proof-16.5')
 from family_rim import main as rim
 rim('narrow36','joined',out_root='proof-16.5')
