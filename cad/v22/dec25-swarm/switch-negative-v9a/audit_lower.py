import sys,json,numpy as np
from pathlib import Path
from compare_caps import load,compare
r,t,l,p=load('key-tool-hot-swap.step');a,u,k,q=load('negative-0.05.step')
# Exclude any triangle spanning the z=3.35 scope plane.
t=t[np.max(t[:,:,2],axis=1)<=3.35+1e-6];u=u[np.max(u[:,:,2],axis=1)<=3.35+1e-6]
out={'reference_to_candidate':compare(t,k,345),'candidate_to_reference':compare(u,l,456)}
print(json.dumps(out,indent=2));Path('native-negative-v9a-reference-lower-surface-audit.json').write_text(json.dumps(out,indent=2)+'\n')
