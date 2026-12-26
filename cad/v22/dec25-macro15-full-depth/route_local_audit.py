"""Representative translation-invariant ortholinear route test; actual source-generated native V9a cutter."""
from full_depth_routing import *
p=Route();n=cq.importers.importStep('../negative-refinement/v9-final-checkpoint/negative-0.05.step').val()
# Center key at (0,0); direct column from y=-22 to 6 as own local route,
# includes adjoining rows at ±19 as applicable.
c=col(0,p)
r=row(0,p);b=branch(0,0,p);x=cross(0,0,p)
# Actual crossing is at y14, nearest upper adjacent row at y19.
a={'col_own':overlap(c,n),'col_left_foreign':overlap(c,n.translate((-19,0,0))),'col_right_foreign':overlap(c,n.translate((19,0,0))),'row_next_foreign':overlap(r,n.translate((0,19,0))),'branch_own':overlap(b,n),'cross_own_socket':overlap(x,n),'cross_next_socket':overlap(x,n.translate((0,19,0))),'cross_row':overlap(x,r),'cross_col':overlap(x,c)}
print(a,flush=True);(Path('full-depth-routing')/'local-route-audit.json').write_text(json.dumps(a,indent=2))
