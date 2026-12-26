(() => {
'use strict';
const $=id=>document.getElementById(id);
const offline=location.protocol==='file:'||window.__PORTA_OFFLINE__===true;
const modes={
 'family-preview':{name:'Porta John · Family layout',scope:true,both:true,familyPreview:true,desc:'Exact family key positions and dimensional stock footprint.',hint:'Layout proxy only. CAD build disabled.'},
 'family-stock':{name:'Porta John · Family stock',route:'/api/family',familyStage:'stock',familyLayout:true,desc:'Build actual native variant outer stock.',hint:'Planned key layout in the preview. Actual generated body is UNCUT stock; no switch cut or lower/hardware claim.'},
 'family-seam':{name:'Porta John · Family joined seam stock',route:'/api/family',familyStage:'seam',familyLayout:true,desc:'Actual native joined three-piece variant stock, nominal 0.10mm seam.',hint:'Planned keys shown in layout proxy; generated pieces are uncut stock. No switch cut, lower/hardware or fit claim.'},
 'family-independent':{name:'Porta John · True split closed stock',route:'/api/family',familyStage:'independent',familyLayout:true,independent:true,desc:'Two native closed standalone stock halves with actual new inner walls.',hint:'Actual independently closed stock only, not joined stock with center removed. Planned keys shown; no full cuts/ports/controller/wiring or fit claim.'},
 rounded:{name:'Porta John · Rounded upper',route:'/api/rounded',scope:true,both:true,gap:true,well:true,desc:'Corrected source-native cap wells and exact 42-key layout.',hint:'Nominal source layout. Rounded upper seats only; lower socket, M4 joints and physical fit are not yet certified.'},
 seam:{name:'Porta John · Split stock',route:'/api/seam',gap:true,shape:true,stock:true,desc:'Three native pieces, original swept seam.',hint:'Uncut stock. Build to inspect the actual seam and exploded pieces.'},
 outer:{name:'Porta John · Uncut stock',route:'/api/outer',shape:true,stock:true,desc:'Source-native outer envelope and wrist contours.',hint:'No switch, seam, hardware or wiring features in this proof.'},
 solid:{name:'Solid · 1×3 fit sample',route:'/api/solid',fixed:'solid',tol:true,desc:'One-piece solid stock, three full native v2 negative cuts.',hint:'Experimental lower negative; geometry checks are not physical print certification.'},
 coupon:{name:'Rounded upper · Two-key coupon',route:'/api/coupon',desc:'Regenerate two upper seats and R4 cap wells at the selected pitch.',hint:'Pitch 21–24 mm. Flat coupon with two upper seats only.'},
 plate:{name:'Flat · Upper-seat proof',route:'/api/generate',scope:true,both:false,editable:true,tol:true,desc:'Build native upper-seat cuts in one flat plate.',hint:'One hand and common Z only. Editable layout; not full Porta John geometry.'},
 'outer-seats':{name:'Legacy · Pointed upper proof',route:'/api/outer-seats',scope:true,both:true,shape:true,editable:true,tol:true,desc:'Earlier upper-seat proof with manual layout.',hint:'Legacy shape can retain pointed fins. Select corrected Rounded upper for nominal Porta John.'},
 macro:{name:'Legacy · Hollow 2×3',route:'/api/example',fixed:'macro',tol:true,desc:'Earlier hollow macropad experiment.',hint:'Not the preferred solid-body construction. Fixed six-key example.'}
};
const nativeDefaults={pitch:19,gap:140,yaw:6,middle:8,ring:4,pinky:-10,thumb:5,inner:-8,outer:8};
const inputs={pitch:'layoutPitch',gap:'layoutGap',yaw:'layoutYaw',middle:'layoutMiddle',ring:'layoutRing',pinky:'layoutPinky',thumb:'layoutThumb',inner:'layoutInner',outer:'layoutOuter'};
function nativeLayout(p){
 const right=[],stag=[0,0,p.middle,p.ring,p.pinky,p.pinky],order=[2,3,1,0,5,4];
 const rot=(x,y,d)=>{const a=d*Math.PI/180;return [x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a)]};
 const append=(x,y,d=0)=>{const [rx,ry]=rot(x,y,p.yaw);right.push({x:rx,y:ry,z:0,rotation:p.yaw+d,mirror_x:false})};
 for(const row of [2,1,0])for(const col of order)append(p.gap/2+col*p.pitch,row*p.pitch+stag[col]);
 const mid=p.gap/2+p.thumb,y=-p.pitch;
 for(const [sign,d] of [[1,p.inner],[0,0],[-1,p.outer]]){let x=mid+sign*p.pitch,px=x-sign*10,py=y-10,Y=y;if(d){const [u,v]=rot(x-px,y-py,d);x=px+u;Y=py+v}append(x,Y,d)}
 return {right,left:right.map(k=>({...k,x:-k.x,rotation:-k.rotation,mirror_x:false}))}
}
function fixedGrid(rows,cols,pitch=19.05){return Array.from({length:rows*cols},(_,i)=>({x:(i%cols-(cols-1)/2)*pitch,y:(Math.floor(i/cols)-(rows-1)/2)*pitch,z:0,rotation:0,mirror_x:false}))}
let layout=nativeLayout(nativeDefaults),scope='both',mode='rounded',family='original42',editHand='right',currentView='live',generated=null,job=null,revision=0,pollTimer=null,busy=false,viewMesh=null;
let previewKeysCount=42,viewer=null,wideOffset=9.5,splitSpacing=0,splitYaw=0,lastJoined36='narrow36';
const connectionIntent=Object.fromEntries(Object.keys(PortaFamilies.specs).map(n=>[n,{assembly_mode:n==='split36'?'split':'joined',usb_ports:[{side:'right',edge:'rear'}],electronic_intent:'undetermined',pointing_module_intent:{device:'none',location:'joined_center'}}]));
function syncIntent(){const p=connectionIntent[family],dual=p.usb_ports.length===2,split=p.assembly_mode==='split';$('assemblyIntent').value=p.assembly_mode;$('usbCount').value=String(p.usb_ports.length);$('electronics').value=p.electronic_intent;$('singleUsb').hidden=dual;$('dualUsb').hidden=!dual;if(dual){$('leftEdge').value=p.usb_ports.find(v=>v.side==='left')?.edge??'rear';$('rightEdge').value=p.usb_ports.find(v=>v.side==='right')?.edge??'rear'}else{$('usbSide').value=p.usb_ports[0].side;$('usbEdge').value=p.usb_ports[0].edge}
 const pointing=p.pointing_module_intent;$('pointingDevice').value=pointing.device;if(split&&pointing.location==='joined_center')pointing.location='split_inner_right';if(!split)pointing.location='joined_center';for(const o of $('pointingLocation').options)o.hidden=split?o.value==='joined_center':o.value!=='joined_center';$('pointingLocation').value=pointing.location;$('pointingLocationBlock').hidden=pointing.device==='none';
 $('pointingNote').textContent=['tps43_touchpad','tps65_touchpad'].includes(pointing.device)&&split?'Standalone split touchpad is intent only; mount region, collisions and electrical build not verified.':['tps43_touchpad','tps65_touchpad'].includes(pointing.device)?'Joined center surface proposal only; board/holder/depth/cable clearance unverified.':'Intent only: physical dimensions, mounting, routing, electrical interface and firmware unverified.';
 $('intentBadge').textContent=(split?'Split stock':'Joined')+' · '+p.usb_ports.length+' USB';
 $('hintText').textContent=modes[mode].hint+' USB/controller/pointing intent is not built.';
 $('intentNote').textContent=split?'True split builds two slim standalone closed uncut stocks with straight finger rows and preserved thumb angles. Users physically angle/space them; equivalent 36-key standalone halves share one body outline. Port position, controller count, routing, electronics, pointing hardware and firmware are intent only; no cuts or hardware included.':'Joined model route. USB count does not define controller topology. Port/pointing and controller choices are intent only, not added to actual CAD.';
}
function saveIntent(){const p=connectionIntent[family],previous=p.assembly_mode;p.assembly_mode=$('assemblyIntent').value;p.electronic_intent=$('electronics').value;p.usb_ports=$('usbCount').value==='2'?[{side:'left',edge:$('leftEdge').value},{side:'right',edge:$('rightEdge').value}]:[{side:$('usbSide').value,edge:$('usbEdge').value}];p.pointing_module_intent={device:$('pointingDevice').value,location:$('pointingLocation').value};syncIntent();if(previous!==p.assembly_mode)updateFamily()}
for(const id of ['assemblyIntent','usbCount','electronics','usbSide','usbEdge','leftEdge','rightEdge','pointingDevice','pointingLocation'])$(id).addEventListener('change',saveIntent);
$('exportIntent').addEventListener('click',()=>{let data={scope:'Assembly choice selects actual uncut stock geometry; USB/controller/pointing choices are intent only and are NOT applied to native CAD builds.',families:connectionIntent};let url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'})),a=document.createElement('a');a.href=url;a.download='porta-family-connection-intent.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)});
const $canvas=$('view');
function handleViewer(s){if(currentView==='cad')$('viewportMeta').textContent=s.triangles.toLocaleString()+' real triangles';else if(currentView==='live')$('viewportMeta').textContent=(modes[mode].stock?'Dimensional stock envelope':previewKeysCount+' key envelopes')+((modes[mode].familyPreview||modes[mode].familyLayout)?' · stock footprint proxy':'')+(!s.supported?' · 2D fallback':'');if(!s.supported)$('viewportHelp').textContent='Top-down fallback · WebGL unavailable'}
viewer=new PortaViewer.Viewer($canvas,handleViewer);
function status(state,title,text,tag){$('statusStrip').dataset.state=state;$('statusIcon').textContent=state==='ready'?'✓':state==='busy'?'◌':state==='error'?'!':'○';$('statusTitle').textContent=title;$('statusText').textContent=text;$('statusTag').textContent=tag;$('announcement').textContent=title+'. '+text}
const capViewLabel={live:'LIVE LAYOUT · PROXY',cad:'GENERATED CAD · ACTUAL STL',studio:'STUDIO · ACTUAL CAD RENDER'};
function previewKeys(){const cfg=modes[mode];if(cfg.stock)return [];if(cfg.independent)return PortaFamilies.arrangedSplit(family,family==='wide36'?wideOffset:null,splitSpacing,splitYaw).keys;if(cfg.familyPreview||cfg.familyLayout){const l=PortaFamilies.layout(family,family==='wide36'?wideOffset:null);return cfg.familyLayout||scope==='both'?[...l.left,...l.right]:l[scope]}if(mode==='coupon')return fixedGrid(1,2,couponPitch()||21);if(cfg.fixed==='solid')return fixedGrid(1,3);if(cfg.fixed==='macro')return fixedGrid(2,3);const l=mode==='rounded'?nativeLayout(nativeDefaults):layout;return scope==='both'&&cfg.both?[...(l.left??[]),...(l.right??[])]:l[scope==='left'?'left':'right']??[]}
function refreshPreview(fit=false){const ks=previewKeys();previewKeysCount=ks.length;viewMesh=modes[mode].independent?PortaViewer.proxyIndependent(ks,PortaFamilies.arrangedSplit(family,family==='wide36'?wideOffset:null,splitSpacing,splitYaw).outline):modes[mode].stock?PortaViewer.proxyStock(Number($('halfWidth').value)||180):(modes[mode].familyPreview||modes[mode].familyLayout||mode==='rounded')?PortaViewer.proxyFamily(ks,PortaFamilies.spec(family),modes[mode].familyLayout?'both':scope):PortaViewer.proxyKeys(ks);if(currentView==='live'){viewer.setMeshes([viewMesh],fit);if(!modes[mode].independent&&(modes[mode].familyPreview||modes[mode].familyLayout||mode==='rounded')){// Common fit datum makes all four family footprint sizes visually comparable; no geometry edit.
viewer.bounds=scope==='right'?[0,180,-108,96,0,24]:scope==='left'?[-180,0,-108,96,0,24]:[-180,180,-108,96,0,24];viewer.requestDraw()}}}
function showView(name,fit=false){
 if(name==='cad'&&!generated?.meshes)return;if(name==='studio'&&!generated?.image)return;
 currentView=name;for(const [n,id] of [['live','liveTab'],['cad','cadTab'],['studio','studioTab']])$(id).classList.toggle('selected',n===name);
 $('modeBadge').textContent='';let dot=document.createElement('i');$('modeBadge').append(dot,document.createTextNode(capViewLabel[name]));$('modeBadge').classList.toggle('proxy',name==='live');
 $('studioImage').hidden=name!=='studio';$canvas.hidden=name==='studio';$('orbitTools').hidden=name==='studio';$('viewportHelp').hidden=name==='studio';document.querySelector('.axis').hidden=name==='studio';$('explodeRow').hidden=name!=='cad'||!generated?.explodable;
 if(name==='live'){refreshPreview(fit);$('viewportMeta').textContent=modes[mode].stock?'Dimensional stock envelope':previewKeysCount+' key envelopes'}
 if(name==='cad'){viewer.setMeshes(generated.meshes,fit);if(generated.explodable)viewer.setExplosion(Number($('explode').value));$('viewportMeta').textContent=generated.report.solids+' native solid(s)'}
 if(name==='studio'){$('studioImage').src=generated.image;$('viewportMeta').textContent='Blender Cycles · actual mesh'}
}
function couponPitch(){
 const pitch=Number($('couponPitch').value);
 return pitch>=21&&pitch<=24?pitch:null;
}
function setControls(){
 const c=modes[mode];
 $('viewTitle').textContent=c.familyPreview||c.familyLayout?'Porta John · '+PortaFamilies.spec(family).label:c.name;$('modeDescription').textContent=family==='compact36'?'289mm candidate: actual native stock/seam and representative CAD proofs exist; complete integrated hardware still pending.':c.desc;$('hintText').textContent=c.hint+' USB/controller/pointing intent is not built.';
 $('couponPitchBlock').hidden=mode!=='coupon';
 $('scopeBlock').hidden=!c.scope;$('scopeBoth').hidden=!c.both;
 if(scope==='both'&&!c.both&&c.scope)scope='right';
 for(const b of document.querySelectorAll('[data-scope]')){const active=b.dataset.scope===scope;b.classList.toggle('selected',active);b.setAttribute('aria-pressed',active)}
 $('splitArrangement').hidden=!c.independent;$('wideOffsetBlock').hidden=family!=='wide36'||c.independent;$('wideOffset').value=wideOffset;$('wideOffsetNote').textContent='+'+(wideOffset*2).toFixed(1)+' mm total opening; 19mm pitch. Source-proven discrete +6/9.5/12mm; native stock check on each build.';$('gapBlock').hidden=!c.gap;$('tolBlock').hidden=!c.tol;
 $('tolerance').min=mode==='solid'?'0':'-.2';$('tolerance').max=mode==='solid'?'.3':'.4';
 $('shapeDetails').hidden=!(c.shape||c.well);
 document.querySelectorAll('.shape-control').forEach(x=>x.hidden=!c.shape);document.querySelectorAll('.well-control').forEach(x=>x.hidden=!c.well);
 $('shapeNote').textContent=c.well?'Exact nominal rounded profile. Verified radius ranges are intentionally narrow.':'Native stock edits are restricted to proven nearby ranges.';
 $('layoutDetails').hidden=!c.editable;$('layoutNote').textContent='Edits apply to this proof target only. Exact constraints can initialize the layout.';
 $('keyCount').textContent=(layout.left?.length||0)+(layout.right?.length||0);
}
function clearGenerated(reason='Build native CAD to inspect and export real geometry.'){
 revision++;clearTimeout(pollTimer);generated=null;job=null;busy=false;
 $('cadTab').disabled=true;$('studioTab').disabled=true;$('render').disabled=true;$('build').disabled=offline||modes[mode].familyPreview;$('outputCard').hidden=true;$('downloads').replaceChildren();
 showView('live',false);if(modes[mode].familyPreview)status('idle',family==='compact36'?'Compact candidate preview':'Family layout preview',family==='compact36'?'Actual source stock/representative cut proof; full hardware/routing integration not yet validated. This is a layout proxy; build disabled.':PortaFamilies.spec(family).label+' · visual footprint and keys only.','PROXY ONLY');else status('idle',offline?'Offline layout preview':'Layout preview ready',offline?'Open the local server source package to build CAD or studio renders.':reason,offline?'OFFLINE':'PROXY');
}
function updateMode(){mode=$('mode').value;setControls();clearGenerated('Build the selected source-native target to inspect actual geometry.')}
function updateFamily(){const old=family;family=$('family').value;let intent=connectionIntent[family];
 if((family==='wide36'||family==='narrow36'||family==='compact36')&&intent.assembly_mode==='split'){if(family!=='compact36')lastJoined36=family;connectionIntent.split36={...intent,assembly_mode:'split'};connectionIntent[family]={...intent,assembly_mode:'joined'};family='split36';$('family').value=family}
 else if(family==='split36'&&intent.assembly_mode==='joined'){connectionIntent[lastJoined36]={...intent,assembly_mode:'joined'};connectionIntent.split36={...intent,assembly_mode:'split'};family=lastJoined36;$('family').value=family}
 if(family==='wide36'||family==='narrow36')lastJoined36=family;
 const isSplit=connectionIntent[family].assembly_mode==='split';for(const o of $('family').options){o.hidden=isSplit?['wide36','narrow36','compact36'].includes(o.value):o.value==='split36'}
 // Assembly mode applies across the family selector; preserve per-model USB intent fields.
 for(const k of ['original42','extended54'])if(k!==family)connectionIntent[k].assembly_mode=isSplit?'split':'joined';
 syncIntent();const f=PortaFamilies.spec(family);$('familyDimensions').textContent=f.keys+' keys · '+f.width+' × '+f.depth+' mm · '+f.pitch+' mm pitch'+(family==='compact36'?' · 107 mm shoulder':'');
 const original=family==='original42',split=connectionIntent[family].assembly_mode==='split';if(split){const q=PortaFamilies.splitOutline(family);$('familyDimensions').textContent=f.keys+' keys · 2 × '+q.halfWidth.toFixed(1)+' × '+q.depth.toFixed(1)+' mm · 0° fixed yaw'}
 const supported=f.enabled;const familyOptions=new Set(['family-preview','family-stock','family-seam']);for(const o of $('mode').options){o.hidden=split?o.value!=='family-independent':o.value==='family-independent'||(original?familyOptions.has(o.value):!familyOptions.has(o.value)||(!supported&&o.value!=='family-preview'))}
 $('mode').disabled=split||(!original&&!supported);$('mode').value=split?'family-independent':original?'rounded':supported?'family-seam':'family-preview';scope='both';updateMode()
}
$('family').addEventListener('change',updateFamily);
function addEvent(id,event,fn){$(id).addEventListener(event,fn)}
for(const [id,get] of [['splitSpacing',v=>{splitSpacing=Math.max(-20,Math.min(160,v))}],['splitYaw',v=>{splitYaw=Math.max(-15,Math.min(30,v))}]])addEvent(id,'change',()=>{const v=Number($(id).value);if(Number.isFinite(v)){get(v);if(currentView==='live')refreshPreview(true)}});
addEvent('mode','change',updateMode);addEvent('wideOffset','change',()=>{const v=Number($('wideOffset').value);if(!Number.isFinite(v)||![6,9.5,12].includes(v)){$('wideOffset').value=wideOffset;status('error','Check shoulder offset','Choose source-proven +6, +9.5 or +12 mm per hand.','INPUT');return}wideOffset=v;setControls();clearGenerated()});
for(const b of document.querySelectorAll('[data-scope]'))b.addEventListener('click',()=>{scope=b.dataset.scope;setControls();clearGenerated()});
addEvent('couponPitch','input',()=>clearGenerated());
for(const id of ['seamGap','tolerance','halfWidth','wristRadius','verticalRadius','thumbRadius'])addEvent(id,'change',()=>clearGenerated());
for(const [id,n] of [['liveTab','live'],['cadTab','cad'],['studioTab','studio']])addEvent(id,'click',()=>showView(n));
document.querySelectorAll('[data-view]').forEach(b=>b.addEventListener('click',()=>{viewer.preset(b.dataset.view);if(b.dataset.view!=='fit')document.querySelectorAll('[data-view]').forEach(t=>t.classList.toggle('selected',t===b))}));
addEvent('explode','input',()=>{const n=Number($('explode').value);$('explodeValue').textContent=n+' mm';if(currentView==='cad'&&generated?.explodable)viewer.setExplosion(n)});
function table(){
 const body=$('keys');body.replaceChildren();
 const ks=layout[editHand]??[];ks.forEach((k,i)=>{const tr=document.createElement('tr'),num=document.createElement('td');num.textContent=i+1;tr.append(num);
 for(const f of ['x','y','z','rotation']){const td=document.createElement('td'),inp=document.createElement('input');inp.type='number';inp.step='.1';inp.value=Number(k[f]??0).toFixed(3);inp.setAttribute('aria-label','Key '+(i+1)+' '+f);inp.onchange=()=>{k[f]=Number(inp.value);clearGenerated()};td.append(inp);tr.append(td)}
 const td=document.createElement('td'),m=document.createElement('input');m.type='checkbox';m.checked=!!k.mirror_x;m.setAttribute('aria-label','Mirror key '+(i+1));m.onchange=()=>{k.mirror_x=m.checked;clearGenerated()};td.append(m);tr.append(td);
 const del=document.createElement('td'),b=document.createElement('button');b.textContent='×';b.setAttribute('aria-label','Remove key '+(i+1));b.onclick=()=>{ks.splice(i,1);table();clearGenerated()};del.append(b);tr.append(del);body.append(tr)});
 $('keyCount').textContent=(layout.left?.length||0)+(layout.right?.length||0);
}
addEvent('editHand','change',()=>{editHand=$('editHand').value;table()});
addEvent('nominalLayout','click',()=>{for(const [k,id] of Object.entries(inputs))$(id).value=nativeDefaults[k];layout=nativeLayout(nativeDefaults);table();clearGenerated()});
addEvent('smallLayout','click',()=>{layout={right:fixedGrid(2,3,21),left:[]};table();clearGenerated()});
addEvent('applyLayout','click',()=>{const p=Object.fromEntries(Object.entries(inputs).map(([k,id])=>[k,Number($(id).value)]));if(Object.values(p).some(v=>!Number.isFinite(v))||p.pitch<10||p.pitch>30||p.gap<60||p.gap>240){status('error','Check layout dimensions','Pitch 10–30 mm; shoulder gap 60–240 mm.','INPUT');return}layout=nativeLayout(p);table();clearGenerated()});
addEvent('addKey','click',()=>{let ks=layout[editHand]??(layout[editHand]=[]);ks.push({x:ks.length?Math.max(...ks.map(k=>k.x))+21:0,y:0,z:0,rotation:0,mirror_x:false});table();clearGenerated()});
addEvent('mirror','click',()=>{layout.left=(layout.right??[]).map(k=>({...k,x:-k.x,rotation:-k.rotation,mirror_x:!k.mirror_x}));editHand='left';$('editHand').value='left';table();clearGenerated()});
addEvent('import','change',async e=>{try{let raw=JSON.parse(await e.target.files[0].text()),l=raw.layout??raw;for(const h of ['right','left']){l[h]??=[];if(!Array.isArray(l[h]))throw Error('Expected right/left arrays');for(const k of l[h]){for(const f of ['x','y','z','rotation']){k[f]=Number(k[f]??0);if(!Number.isFinite(k[f]))throw Error('Invalid key '+f)}k.mirror_x=!!k.mirror_x}}layout=l;table();clearGenerated()}catch(e){status('error','Import failed',e.message,'INPUT')}});
addEvent('export','click',()=>{let url=URL.createObjectURL(new Blob([JSON.stringify(layout,null,2)],{type:'application/json'})),a=document.createElement('a');a.href=url;a.download='porta-layout.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)});
async function post(url,data){const r=await fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)}),j=await r.json();if(!r.ok)throw Error(j.error??'Request failed');return j}
async function getMesh(dir,file,part){const r=await fetch(dir+file);if(!r.ok)throw Error('Generated mesh download failed');return PortaViewer.parseSTL(await r.arrayBuffer(),part)}
function link(dir,file,title){const a=document.createElement('a');a.href=dir+file;a.download=file;a.textContent=title+' ↓';$('downloads').append(a)}
function outputReport(r,dir){$('outputCard').hidden=false;$('downloads').replaceChildren();
 const split=['seam','rounded-upper','family-seam'].includes(r.mode)&&r.parts?.length===3,independent=r.mode==='family-independent'&&r.parts?.length===2;
 link(dir,'plate.step',split||independent?'Assembly STEP':'CAD STEP');link(dir,'plate.stl',split||independent?'Inspection STL':r.mode==='solid'?'Sample STL':'Inspection STL');link(dir,'result.json','Validation report');
 if(split||independent)for(const label of (independent?['left','right']:['left','center','right'])){link(dir,label+'-stock.step',label+' STEP');link(dir,label+'-stock.stl',label+' STL')}
 if(r.example){link(dir,'case-PRINT.stl','Case print STL');link(dir,'cover-PRINT.stl','Cover print STL')}
 $('auditBadge').textContent=r.mesh_audit_passed===false?'MESH REVIEW':r.valid?'VALID B-REP':'REVIEW';let text=r.scope??'';
 if(r.mesh_audit_passed!==undefined)text+='\nRaw STL audit: '+(r.mesh_audit_passed?'passed':'failed — inspection only');
 if(r.assembly_mode!=='split'&&r.outward_offset_mm!==undefined&&r.family==='wide36')text+='\nRigid outward shift '+r.outward_offset_mm.toFixed(1)+' mm per hand, total opening +'+(2*r.outward_offset_mm).toFixed(1)+'mm. Pitch unchanged.';
 if(r.assembly_mode==='split')text+='\nTwo independently closed native stock halves; straight internal finger rows (0°), thumb relative yaws preserved, slim key-envelope-driven inside/rear/outer walls, no center piece. Hardware and full cuts not integrated.';
 if(r.planned_key_count!==undefined)text+='\nPlanned key positions: '+r.planned_key_count+'; actual seat cuts: '+r.keys+' (uncut native stock).';
 if(r.mode==='rounded-coupon')text+='\nRegenerated at '+r.pitch_mm+' mm key pitch.';
 if(r.seam_gap_mm!==undefined)text+='\nActual seam gap: '+r.seam_gap_mm.toFixed(2)+' mm (not visual explosion)';
 if(r.well_parameters)text+='\nNative rounded well R'+r.well_parameters.vertical_fillet+' / R'+r.well_parameters.shallow_thumb_fillet+'; original nominal layout';
 if(r.print_orientation)text+='\nOrientation: '+r.print_orientation.orientation+'; downward >45° area '+r.print_orientation.downward_steeper_than_45deg_from_vertical.area_mm2.toFixed(2)+'mm². Not support-free certified.';
 if(r.bridge_screen?.max_bounded_bridge_span_mm!==undefined)text+='\nGeometry screen: max bounded bridge '+r.bridge_screen.max_bounded_bridge_span_mm+' mm; unbounded patch '+r.bridge_screen.max_unbounded_patch_mm2+'mm².';
 if(r.parts)for(const p of r.parts){text+='\n'+p.label+' · '+(p.mesh_audit_passed?'mesh pass':'mesh review')+' · downward >45° area '+p.print_orientation.downward_steeper_than_45deg_from_vertical.area_mm2.toFixed(2)+'mm²'}
 $('reportText').textContent=text;
}
async function poll(localJob,rev,phase){
 try{
  const r=await fetch('/jobs/'+localJob+'/status.json?'+Date.now(),{cache:'no-store'});if(!r.ok)throw Error('Job status unavailable');const s=await r.json();
  if(rev!==revision||localJob!==job)return;
  if(s.state==='failed')throw Error(s.error??'Native build failed');
  if(['ready','rendered','render_failed'].includes(s.state)){
   const report=s.result,dir='/jobs/'+localJob+'/';let fresh=!generated;
   if(fresh){const explode=['seam','rounded-upper','family-seam'].includes(report.mode)&&report.parts?.length===3;let meshes=explode?await Promise.all(['left','center','right'].map(n=>getMesh(dir,n+'-stock.stl',n))):[await getMesh(dir,'plate.stl','actual')];if(rev!==revision)return;generated={meshes,report,explodable:explode,image:null};outputReport(report,dir);$('cadTab').disabled=false;showView('cad',false)}
   if(s.state==='rendered'){generated.image=dir+'render.png?'+Date.now();$('studioTab').disabled=false;link(dir,'render.png','Studio PNG');showView('studio');status('ready','Studio render ready','Actual generated CAD · '+s.render_quality+' image'+(generated.explodable?' · '+s.render_explosion_mm+' mm display spacing':''),'STUDIO')}
   else if(s.state==='render_failed'){status('error','Studio render failed',s.error??'Blender did not complete.','CAD READY')}
   else{status(report.valid&&report.mesh_audit_passed!==false?'ready':'error',report.mesh_audit_passed===false?'CAD ready · mesh review':'Native CAD ready',report.solids+' solid(s) · '+(report.planned_key_count!==undefined?'uncut stock / '+report.planned_key_count+' planned positions':report.keys+' seats')+' · '+(report.mesh_audit_passed===false?'mesh audit failed — inspection only':'open validation details for scope and limits'),'CAD')}
   busy=false;$('build').disabled=offline;$('render').disabled=offline;return
  }
  const titles={queued:'Build queued',generating:'Generating native CAD',render_queued:'Studio render queued',rendering:'Rendering studio image'};
  status('busy',titles[s.state]??'Working',phase==='render'?'Real mesh, materials and lighting. This may take a few minutes.':'Building real geometry and checking B-reps/STL. This may take a few minutes.','RUNNING');
  pollTimer=setTimeout(()=>poll(localJob,rev,phase),1000)
 }catch(e){if(rev!==revision)return;busy=false;$('build').disabled=offline;$('render').disabled=offline||!generated;status('error','Job needs attention',e.message,'REVIEW')}
}
addEvent('build','click',async()=>{
 if(offline||busy||modes[mode].familyPreview)return;
 const pitch=mode==='coupon'?couponPitch():null;
 if(mode==='coupon'&&pitch===null){status('error','Check key pitch','Enter a pitch from 21 to 24 mm.','INPUT');return}
 const cfg=modes[mode];clearGenerated();busy=true;$('build').disabled=true;$('render').disabled=true;const rev=revision;
 status('busy','Submitting native build','The layout proxy remains visible while native CAD is generated.','RUNNING');
 try{const hand=scope==='left'?'left':'right';const data=mode==='coupon'?{pitch_mm:pitch}:{family,family_stage:cfg.familyStage,outward_offset_mm:family==='wide36'?wideOffset:0,layout:cfg.fixed?{right:[{x:0,y:0}]}:layout,hand:cfg.fixed?'right':hand,both_hands:scope==='both'&&!!cfg.both,seat_tolerance:Number($('tolerance').value),seam_gap:Number($('seamGap').value),vertical_radius:Number($('verticalRadius').value),thumb_radius:Number($('thumbRadius').value),outer:{half_width:Number($('halfWidth').value),wrist_revolve_radius:Number($('wristRadius').value)}};
 const r=await post(cfg.route,data);if(revision!==rev)return;job=r.job;poll(job,rev,'build')
 }catch(e){if(revision!==rev)return;busy=false;$('build').disabled=offline;status('error','Build could not start',e.message,'INPUT')}
});
addEvent('render','click',async()=>{if(offline||busy||!generated||!job)return;busy=true;$('render').disabled=true;$('build').disabled=true;const rev=revision;status('busy','Submitting studio render','Actual CAD mesh, material and lighting; no proxy substituted.','RUNNING');try{await post('/api/render',{job,quality:$('quality').value,material:$('material').value,explosion:generated.explodable?Number($('explode').value):0});poll(job,rev,'render')}catch(e){if(rev!==revision)return;busy=false;$('build').disabled=offline;$('render').disabled=offline;status('error','Render could not start',e.message,'REVIEW')}});
if(offline){document.querySelector('.local-indicator').textContent='Offline layout';$('build').disabled=true;$('render').disabled=true}
$('mode').value='rounded';syncIntent();table();setControls();refreshPreview(true);showView('live');status('idle',offline?'Offline layout preview':'Layout preview ready',offline?'Run the local server from the source package for real CAD and studio renders.':'Build real native CAD to inspect or export actual geometry.',offline?'OFFLINE':'PROXY');
})();
