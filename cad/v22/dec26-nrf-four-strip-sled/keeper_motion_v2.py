from socket_sled_native_v2 import *
import json
D=R/'out-capture-gap-v2'
def ld(n):return cq.importers.importStep(str(D/(n+'.step'))).val()
def co(a,b):return sum(s.Volume() for s in a.intersect(b).Solids())
m=ld('sled-main-native');k=ld('sled-keeper-native');f=cq.Compound.makeCompound([ld('female-housing'),ld('female-metal')])
r={'positive_lip_downward_at_point2_mm3':co(m,f.translate((0,0,-.2))),'paths':[]}
for shift in [.25,.5,1,1.5,2]:
 path=[(shift,z) for z in [6,5,4,3,2,1,0]]+[(y,0)for y in [shift*.75,shift*.5,shift*.25,0]]
 records=[]
 for y,z in path:
  q=k.translate((0,y,z));records.append({'dy':y,'dz':z,'main':co(m,q),'female':co(f,q)})
 r['paths'].append(records);print(shift,max(max(x['main'],x['female']) for x in records),flush=True)
 if max(max(x['main'],x['female'])for x in records)<1e-6:break
(D/'keeper-insertion-alternate.json').write_text(json.dumps(r,indent=2))
