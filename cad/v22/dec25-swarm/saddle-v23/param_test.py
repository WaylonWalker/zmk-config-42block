from saddle_r6_v23 import cap,Saddle
from dataclasses import replace
import sys
which=sys.argv[1]
p=replace(Saddle(),stem_width=1.27) if which=='stem' else replace(Saddle(),sweep_radius=105)
s=cap(p)
print(which,'valid',s.isValid(),len(s.Solids()),'volume',s.Volume(),flush=True)
