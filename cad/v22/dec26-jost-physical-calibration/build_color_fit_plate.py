"""Package actual verified separate source-native cap and inlays. No mesh repair.
Only 3MF index conversion and build-item translations. No slicer settings.
"""
from pathlib import Path
from xml.etree import ElementTree as E
import argparse, json, struct, hashlib, zipfile, shutil
NS='http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
E.register_namespace('',NS)
Q=lambda x:'{'+NS+'}'+x
COLORS={'cap-with-inlay-recess':'#20232AFF','ivory':'#EEE3CEFF','teal':'#44B9B3FF','amber':'#F7B842FF'}
PICKS=[('00-left-05','Tab icon'),('19-right-09','J / Backspace icon / 4'),('37-left-20','Alt / Tab saddle')]
DEF_NAMES=['dark cap','ivory base legend','teal layer 1','amber layer 2']
COLOR_KEYS=list(COLORS)
REL='''<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>'''
CTYPE='''<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>'''
def read_stl(p):
 b=p.read_bytes(); n=struct.unpack_from('<I',b,80)[0];assert len(b)==84+50*n,p
 v=[]; lookup={};tris=[]; raw=[]
 for i in range(n):
  row=[]; rr=[]
  for j in range(3):
   a=84+50*i+12+12*j;k=b[a:a+12];rr.append(k)
   if k not in lookup:lookup[k]=len(v);v.append(struct.unpack('<fff',k))
   row.append(lookup[k])
  tris.append(row);raw.append(rr)
 return v,tris,raw,hashlib.sha256(b).hexdigest()
def f32str(v):return format(v,'.9g')
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--source',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();out=args.out;out.mkdir(parents=True,exist_ok=True)
 model=E.Element(Q('model'),{'unit':'millimeter','{http://www.w3.org/XML/1998/namespace}lang':'en-US'});resources=E.SubElement(model,Q('resources'));bm=E.SubElement(resources,Q('basematerials'),{'id':'1'})
 for n,c in zip(DEF_NAMES,COLORS.values()):E.SubElement(bm,Q('base'),{'name':n,'displaycolor':c})
 build=E.SubElement(model,Q('build'));objid=2;manifest=[];raw_check={}
 for idx,(folder,label) in enumerate(PICKS):
  src=args.source/folder; audit=json.loads((src/'native-icon-raw-audit.json').read_text());assert audit['exact_material_reassembled_difference_mm3']==[0,0]
  cp=out/'individual'/folder;cp.mkdir(parents=True,exist_ok=True)
  audit_by={x['file']:x for x in audit['raw']};children=[];zmin=float('inf');tri_total=0;entries=[]
  for p in sorted(src.glob('*.stl'),key=lambda p:(p.name!='cap-with-inlay-recess.stl',p.name)):
   a=audit_by[p.name];assert a['connected_components']==a['expected_components'] and all(a[k]==0 for k in ['degenerate','boundary_edges','nonmanifold_edges','winding_conflict_edges']),p
   vv,tt,raw,h=read_stl(p);assert len(tt)==a['triangles'];zmin=min(zmin,min(x[2]for x in vv));tri_total+=len(tt)
   key=next(k for k in COLOR_KEYS if p.stem.startswith(k));pid=COLOR_KEYS.index(key)
   o=E.SubElement(resources,Q('object'),{'id':str(objid),'type':'model','name':f'{label} — {DEF_NAMES[pid]}','pid':'1','pindex':str(pid)})
   mesh=E.SubElement(o,Q('mesh'));vs=E.SubElement(mesh,Q('vertices'));ts=E.SubElement(mesh,Q('triangles'))
   for x,y,z in vv:E.SubElement(vs,Q('vertex'),{'x':f32str(x),'y':f32str(y),'z':f32str(z)})
   for x,y,z in tt:E.SubElement(ts,Q('triangle'),{'v1':str(x),'v2':str(y),'v3':str(z)})
   raw_check[objid]=raw;children.append(objid);entries.append({'source_file':p.name,'sha256':h,'triangles':len(tt),'expected_separate_shells':a['expected_components'],'material':DEF_NAMES[pid]});objid+=1
   shutil.copy2(p,cp/p.name)
  for p in src.glob('*.step'):shutil.copy2(p,cp/p.name)
  shutil.copy2(src/'native-icon-raw-audit.json',cp/'native-icon-raw-audit.json');shutil.copy2(src/'inlay-audit.json',cp/'inlay-audit.json')
  o=E.SubElement(resources,Q('object'),{'id':str(objid),'type':'model','name':label});cc=E.SubElement(o,Q('components'))
  for child in children:E.SubElement(cc,Q('component'),{'objectid':str(child)})
  # Native original body axis stays unchanged; translate per-cap to build plane.
  shift=(15+25*idx,15,-zmin);E.SubElement(build,Q('item'),{'objectid':str(objid),'transform':'1 0 0 0 1 0 0 0 1 '+' '.join(format(x,'.12g')for x in shift),'printable':'1'});objid+=1
  manifest.append({'cap':label,'source':folder,'triangles':tri_total,'translation_mm':shift,'sources':entries,'actual_exact_native_material_difference_mm3':audit['exact_material_reassembled_difference_mm3']})
 model_bytes=E.tostring(model,encoding='utf-8',xml_declaration=True)
 file=out/'Jost-native-three-cap-calibration.3mf'
 with zipfile.ZipFile(file,'w',zipfile.ZIP_DEFLATED) as z:z.writestr('[Content_Types].xml',CTYPE);z.writestr('_rels/.rels',REL);z.writestr('3D/3dmodel.model',model_bytes)
 with zipfile.ZipFile(file) as z:assert z.testzip() is None;root=E.fromstring(z.read('3D/3dmodel.model'))
 # Verify every ordered triangle coordinate is still exactly the original float32 bytes.
 for o in root.find(Q('resources')).findall(Q('object')):
  n=int(o.attrib['id']);m=o.find(Q('mesh'))
  if m is None:continue
  vs=[struct.pack('<fff',*[float(v.attrib[k])for k in ('x','y','z')])for v in m.find(Q('vertices'))]
  tt=[[vs[int(t.attrib[k])]for k in ('v1','v2','v3')]for t in m.find(Q('triangles'))]
  assert tt==raw_check[n],n
 (out/'manifest.json').write_text(json.dumps({'scope':'Native exact source cap and separate native inlays, no mesh repair; raw STL triangle float32 coordinates unchanged in 3MF; display colors only, no slicer preset or physical claim','caps':manifest,'3mf_sha256':hashlib.sha256(file.read_bytes()).hexdigest()},indent=2)+'\n')
 print([(m['cap'],m['triangles'])for m in manifest],file.stat().st_size)
if __name__=='__main__':main()
