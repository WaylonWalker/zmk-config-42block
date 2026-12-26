(()=>{'use strict';
const $=id=>document.getElementById(id);
const joined=[['wide36','36','Full width · 360',360,185],['narrow322','36','Narrow · 322',322,185],['compact289','36','Compact · 289',289,185],['original42','42','Original',360,185],['extended54','54','Extended',360,204]];
const split=[['split36','36','Standalone',128.8,173.78],['original42','42','Standalone',147.8,173.78],['extended54','54','Standalone',147.8,192.78]];
const macro=[['macro3','3','Fit sample',70.1,40],['macro9','9','Compact',92,84],['macro15','15','Desk pad',116,148]];
let product='keyboard',architecture='joined',model='original42',offset=9.5,spacing=0,yaw=0,view='fast',camera='iso',revision=0,manifest=null,meshData=new Map(),activeMeshes=[],rendered=null,buildOutput=null,buildInspect=false,requestBusy=false,renderGeneration=0;
const viewer=new PortaViewer.Viewer($('view'),s=>{
 if(view==='fast'&&manifest)$('meshStats').textContent=buildInspect?(`${s.triangles.toLocaleString()} actual triangles`):(`${manifest.keys.length} caps · ${s.uniqueBuffers??0} shared meshes`);
 if(!s.supported){$('viewHint').textContent='WebGL unavailable · actual native STEP/STL downloads remain available';}
});
function tell(title,text,state='ready'){
 $('statusTitle').textContent=title;$('statusText').textContent=text;$('announcement').textContent=title+'. '+text;
 $('stateIcon').textContent=state==='error'?'!':state==='loading'?'◌':'●';$('stateIcon').style.color=state==='error'?'#a76358':state==='loading'?'#b48c41':'#72a08b';
}
function busy(show,title='Opening native source',msg='Building actual native BReps, then loading the geometry once.'){
 $('loader').hidden=!show;$('loaderTitle').textContent=title;$('loaderText').textContent=msg;
 $('sceneChip').classList.toggle('loading',show);$('sceneChip').querySelector('b').textContent=show?'Native loading':'Native review';
}
function row(){return product==='macro'?macro:(architecture==='split'?split:joined)}
function current(){return row().find(x=>x[0]===model)||row()[0]}
function controls(){
 const r=current();$('keyboardTab').classList.toggle('active',product==='keyboard');$('macroTab').classList.toggle('active',product==='macro');$('keyboardControls').hidden=product==='macro';
 $('joined').classList.toggle('active',architecture==='joined');$('split').classList.toggle('active',architecture==='split');
 $('joined').setAttribute('aria-pressed',architecture==='joined');$('split').setAttribute('aria-pressed',architecture==='split');$('models').replaceChildren();
 for(const [id,n,label]of row()){const b=document.createElement('button');b.className='model-card'+(id===model?' active':'');b.dataset.model=id;b.setAttribute('aria-pressed',id===model);const a=document.createElement('b'),t=document.createElement('small');a.textContent=n;t.textContent=label;b.append(a,t);b.onclick=()=>{if(model!==id){model=id;loadPreview()}};$('models').append(b)}
 $('keyCount').textContent=manifest?.keys.length??r[1];let w=manifest?.spec.stock_width_mm??r[3],d=manifest?.spec.stock_depth_mm??r[4];
 if(architecture==='split'&&product==='keyboard'){w=manifest?.spec.split_contract?.half_width_mm??r[3];$('modelWidth').textContent='2×'+Number(w).toFixed(1)}else $('modelWidth').textContent=Number(w).toFixed(1).replace(/\.0$/,'');
 $('modelDepth').textContent=Number(d).toFixed(1).replace(/\.0$/,'');$('familyName').textContent=(r[2]+' '+r[1]).toUpperCase();$('viewTitle').textContent=product==='macro'?'Macro '+r[1]:'Porta John '+r[1]+(architecture==='split'?' Split':'');
 $('viewSubtitle').textContent=product==='macro'?r[2]+' · native review geometry':architecture==='split'?'Independent halves · native rounded capwell review':'Joined · native rounded capwell review';
 $('wideControls').hidden=!(model==='wide36'&&architecture==='joined');$('splitControls').hidden=architecture!=='split'||product==='macro';
 $('buildScope').hidden=!(model==='original42'&&architecture==='joined');$('proofKind').textContent=model==='macro3'?'Solid fit sample':model==='compact289'&&architecture==='joined'?'289 mm compact candidate':model==='narrow322'&&architecture==='joined'?'322 mm narrow candidate':'Native upper well';
 $('proofScope').textContent=model==='macro3'?'Actual full negative sample; physical fit pending.':model==='macro9'?'Native stock/well study only; electronics not recovered.':'Actual stock, rounded well and provisional cap placement. Full switches/electronics not included.';
 $('buildLabel').textContent=model==='macro3'?'Build solid sample':model==='original42'&&architecture==='joined'?'Build upper seats':'Export upper proof';
 $('build').disabled=!manifest||requestBusy;$('download').disabled=!manifest;
}
function changeProduct(next){if(product===next)return;product=next;architecture='joined';model=next==='macro'?'macro9':'original42';loadPreview()}
$('keyboardTab').onclick=()=>changeProduct('keyboard');$('macroTab').onclick=()=>changeProduct('macro');
function changeAssembly(a){if(architecture===a)return;architecture=a;if(a==='split'&&['wide36','narrow322','compact289','narrow36'].includes(model))model='split36';if(a==='joined'&&model==='split36')model='narrow322';spacing=yaw=0;$('splitSpacing').value=0;$('splitYaw').value=0;$('spacingValue').textContent='0 mm';$('yawValue').textContent='0°';loadPreview()}
$('joined').onclick=()=>changeAssembly('joined');$('split').onclick=()=>changeAssembly('split');
$('wideOffset').onchange=()=>{offset=Number($('wideOffset').value);loadPreview()};
function arrangement(){spacing=Number($('splitSpacing').value);yaw=Number($('splitYaw').value);$('spacingValue').textContent=spacing+' mm';$('yawValue').textContent=yaw+'°';rendered=null;renderGeneration++;if(manifest&&view==='fast'&&!buildInspect)applyScene(false);if(view==='studio')openStudio(false)}
$('splitSpacing').oninput=arrangement;$('splitYaw').oninput=arrangement;
for(const id of ['material','quality'])$(id).onchange=()=>{rendered=null;renderGeneration++;if(view==='studio')openStudio(false)};
async function post(url,data){const r=await fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)}),j=await r.json();if(!r.ok)throw Error(j.error||'Request failed');return j}
async function status(job){const r=await fetch('/api/status/'+job,{cache:'no-store'}),j=await r.json();if(!r.ok)throw Error(j.error||'Job unavailable');return j}
function delay(ms){return new Promise(r=>setTimeout(r,ms))}
async function getMesh(p,part,rgb){const r=await fetch(p.stl);if(!r.ok)throw Error('Native STL unavailable');const ab=await r.arrayBuffer();
 if(globalThis.crypto?.subtle){const b=await crypto.subtle.digest('SHA-256',ab),hash=Array.from(new Uint8Array(b),x=>x.toString(16).padStart(2,'0')).join('');if(hash!==p.sha256)throw Error('Native asset hash mismatch')}
 const m=PortaViewer.parseSTL(ab,part,rgb.map(v=>v/255));if(m.count/3!==p.triangles)throw Error('Native triangle count mismatch');return m
}
function pose(p){
 let [x,y,z]=p.translation_mm,r=p.rotation_xyz_deg[2];
 if(manifest.assembly==='split'&&['left','right'].includes(p.hand)){const sign=p.hand==='right'?1:-1,a=sign*yaw*Math.PI/180,c=Math.cos(a),s=Math.sin(a),anchor=sign*70;[x,y]=[anchor+(x-anchor)*c-y*s+sign*spacing/2,(x-anchor)*s+y*c];r+=sign*yaw}
 return {offset:[x,y,z],yaw:r}
}
function applyScene(fit=true){if(!manifest)return;activeMeshes=manifest.instances.map(p=>({...meshData.get(p.asset),...pose(p),part:p.hand,id:p.id,role:p.role}));viewer.setMeshes(activeMeshes,fit)}
async function loadPreview(){
 const local=++revision;renderGeneration++;manifest=null;rendered=null;buildOutput=null;buildInspect=false;requestBusy=false;view='fast';updateTabs();$('output').hidden=true;controls();busy(true,'Opening native source','Generating or loading the selected native CAD proof.');tell('Preparing native geometry','Actual source-derived meshes. Changing layouts never edits the geometry in view.','loading');
 try{
  const {job}=await post('/api/preview',{model,assembly:architecture,offset});while(local===revision){let s=await status(job);if(s.state==='failed')throw Error(s.error);if(s.state==='ready'){
   const next=s.manifest,entries=Object.entries(next.assets);const first=Object.fromEntries(next.instances.map(x=>[x.asset,x]));const loaded=await Promise.all(entries.map(async([id,p])=>[id,await getMesh(p,first[id].hand,first[id].rgb)]));if(local!==revision)return;
   // One atomic swap, after every pinned actual mesh is validated. No per-cap load/pop.
   meshData=new Map(loaded);manifest=next;controls();applyScene(true);busy(false);tell('Native preview ready',next.scope);$('infoScope').textContent=next.scope;$('modeBadge').innerHTML='<span></span> FAST · NATIVE MESH';return
  }await delay(700)}
 }catch(e){if(local!==revision)return;busy(false);tell('Native preview could not load',e.message,'error');$('sceneChip').querySelector('b').textContent='Native source error';$('modeBadge').textContent='NO CURRENT NATIVE PREVIEW';viewer.setMeshes([]);controls()}
}
function updateTabs(){
 $('fastTab').setAttribute('aria-pressed',view==='fast');$('studioTab').setAttribute('aria-pressed',view==='studio');$('view').hidden=view==='studio';$('studioImage').hidden=view!=='studio'||!rendered;$('viewTools').hidden=view==='studio';$('viewHint').hidden=view==='studio';$('renderNow').hidden=view!=='studio'||!!rendered;$('modeBadge').innerHTML='<span></span> '+(view==='studio'?'STUDIO · ACTUAL NATIVE CAD':'FAST · NATIVE MESH')
}
$('fastTab').onclick=()=>{view='fast';buildInspect=false;updateTabs();if(!manifest){busy(true,'Opening native source','Waiting for every actual native mesh.');return}busy(false);applyScene(false);tell('Native preview ready',manifest.scope)};
$('studioTab').onclick=()=>{if(manifest)openStudio(true)};
function openStudio(start){view='studio';updateTabs();if(rendered){$('studioImage').src=rendered.image;$('studioImage').hidden=false;tell('Studio render ready',rendered.meta.scope);return}if(start)renderScene();else tell('Studio settings changed','Render the actual native scene again.')}
$('renderNow').onclick=()=>renderScene();
async function renderScene(){if(!manifest||requestBusy)return;const local=revision,token=++renderGeneration;requestBusy=true;controls();busy(true,'Rendering in Blender Cycles','Actual native geometry, camera, material and studio lighting.');tell('Studio render queued','The same pinned native geometry is rendered, not a concept image.','loading');$('renderNow').hidden=true;
 try {const {job}=await post('/api/render',{key:manifest.key,quality:$('quality').value,material:$('material').value,camera:camera==='fit'?'iso':camera,spacing,yaw,build:buildOutput?.job||null});while(local===revision){const s=await status(job);if(s.state==='failed')throw Error(s.error);if(s.state==='rendered'){requestBusy=false;controls();busy(false);if(token!==renderGeneration){rendered=null;if(view==='studio')openStudio(false);return}rendered=s;if(view==='studio'){updateTabs();$('studioImage').src=s.image;$('studioImage').hidden=false;tell('Studio render ready',s.meta.scope)}return}await delay(1100)}
 }catch(e){if(local!==revision)return;requestBusy=false;controls();busy(false);updateTabs();tell('Studio render needs attention',e.message,'error')}
}
for(const b of document.querySelectorAll('[data-camera]'))b.onclick=()=>{const n=b.dataset.camera;viewer.preset(n);if(n!=='fit'){camera=n;document.querySelectorAll('[data-camera]').forEach(x=>x.classList.toggle('selected',x===b));rendered=null;renderGeneration++}};
function link(url,label,name){const a=document.createElement('a');a.href=url;a.download=name||url.split('/').pop();a.textContent=label+' ↓';return a}
function exportProof(){if(!manifest)return;$('output').hidden=false;$('outputScope').textContent=manifest.scope;$('outputFiles').replaceChildren();for(const [id,p]of Object.entries(manifest.assets)){if(id.startsWith('body-')){$('outputFiles').append(link(p.step,id.replace('body-','')+' STEP',id+'.step'),link(p.stl,id.replace('body-','')+' STL',id+'.stl'))}}
}
$('download').onclick=exportProof;
$('build').onclick=async()=>{if(!manifest||requestBusy)return;if(!(model==='macro3'||model==='original42'&&architecture==='joined')){exportProof();tell('Native upper proof exports ready',manifest.scope);return}const local=revision;requestBusy=true;controls();tell('Building native proof','The fast native scene remains visible while actual switch-seat source geometry is generated.','loading');
 try{const {job}=await post('/api/build',{key:manifest.key,hand:$('hand').value});while(local===revision){const s=await status(job);if(s.state==='failed')throw Error(s.error);if(s.state==='built'){buildOutput={...s,job};rendered=null;renderGeneration++;requestBusy=false;controls();if(view==='studio')openStudio(false);$('output').hidden=false;$('outputScope').textContent=s.report.scope;$('outputFiles').replaceChildren();for(const f of s.files)$('outputFiles').append(link(f.url,f.name,f.name));const inspect=document.createElement('button');inspect.className='secondary';inspect.textContent='Inspect actual build';inspect.onclick=async()=>{const p=s.files.find(x=>x.name==='plate.stl');const r=await fetch(p.url);if(!r.ok)throw Error('Build mesh unavailable');const m=PortaViewer.parseSTL(await r.arrayBuffer(),'actual',[.25,.38,.4]);view='fast';buildInspect=true;updateTabs();viewer.setMeshes([m],true);$('modeBadge').textContent='ACTUAL BUILT STL';tell('Native build inspected',s.report.scope)};$('outputFiles').append(inspect);tell(s.report.mesh_audit_passed===false?'Build ready · mesh review':'Actual native build ready',s.report.scope,s.report.mesh_audit_passed===false?'error':'ready');return}await delay(900)}
 }catch(e){if(local!==revision)return;requestBusy=false;controls();tell('Native build needs attention',e.message,'error')}
};
$('infoButton').onclick=()=>{$('infoScope').textContent=manifest?.scope||'Actual native source geometry is loading.';$('infoDialog').showModal()};
window.__portaTest={get state(){return {model,architecture,product,view,revision,manifest,instanceCount:activeMeshes.length,meshBuffers:viewer.buffers.size,camera:{yaw:viewer.yaw,pitch:viewer.pitch,zoom:viewer.zoom},supported:viewer.supported}},viewer,applyScene};
controls();loadPreview();
})();
