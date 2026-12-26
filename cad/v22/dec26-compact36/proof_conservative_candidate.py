"""Native representative compact joined36 proof at conservative 13.5mm inward per hand."""
from family import *
from family_proof import main
f=replace(PRESETS['narrow36'],outward_offset_mm=-13.5)
PRESETS['narrow36']=f
if __name__=='__main__':main('narrow36')
