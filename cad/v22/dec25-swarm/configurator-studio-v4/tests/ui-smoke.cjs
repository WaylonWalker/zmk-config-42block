const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),PV=require('../viewer.js');
function buildContext(offline=false){
 const html=fs.readFileSync(require('node:path').join(__dirname,'../index.html'),'utf8'),source=fs.readFileSync(require('node:path').join(__dirname,'../app.js'),'utf8');
 class El{constructor(id=''){this.id=id;this.children=[];this.dataset={};this.handlers={};this.hidden=false;this.disabled=false;this.value='';this.textContent='';this.style={};const set=new Set();this.classList={toggle:(n,force)=>force===undefined?(set.has(n)?set.delete(n):set.add(n)):force?set.add(n):set.delete(n),add:n=>set.add(n),remove:n=>set.delete(n),contains:n=>set.has(n)}}addEventListener(n,f){this.handlers[n]=f}replaceChildren(){this.children=[]}append(...c){this.children.push(...c)}setAttribute(k,v){this[k]=v}async event(n,arg={}){return this.handlers[n]?.(arg)}}
 const byId=Object.fromEntries([...html.matchAll(/id="([^"]+)"/g)].map(m=>[m[1],new El(m[1])]));
 const scope=['left','right','both'].map(v=>{const e=byId['scope'+v[0].toUpperCase()+v.slice(1)];e.dataset.scope=v;return e});
 const views=['iso','top','front','fit'].map(v=>{const e=new El();e.dataset.view=v;return e});
 const values={mode:'rounded',seamGap:'.1',verticalRadius:'4',thumbRadius:'80',tolerance:'0',halfWidth:'180',wristRadius:'60',explode:'28',quality:'studio',material:'slate',editHand:'right',layoutPitch:'19',layoutGap:'140',layoutYaw:'6',layoutMiddle:'8',layoutRing:'4',layoutPinky:'-10',layoutThumb:'5',layoutInner:'-8',layoutOuter:'8'};for(const [k,v] of Object.entries(values))byId[k].value=v;
 const aux={'.axis':new El(),'.local-indicator':new El()},cls={'.shape-control':[new El(),new El()],'.well-control':[new El(),new El()]};
 const doc={getElementById:id=>{assert(byId[id],'missing DOM '+id);return byId[id]},querySelectorAll:s=>s==='[data-scope]'?scope:s==='[data-view]'?views:cls[s]||[],querySelector:s=>aux[s],createElement:()=>new El(),createTextNode:t=>t};
 let lastMeshes=[],lastExplosion=null,postLog=[],phase='build';
 class Viewer{constructor(){this.supported=true}setMeshes(m){lastMeshes=m}setExplosion(m){lastExplosion=m}preset(){}}
 const report={mode:'rounded-upper',valid:true,solids:3,keys:42,mesh_audit_passed:true,seam_gap_mm:.1,well_parameters:{vertical_fillet:4,shallow_thumb_fillet:80},scope:'Actual proof only',parts:['left','center','right'].map(label=>({label,mesh_audit_passed:true,print_orientation:{downward_steeper_than_45deg_from_vertical:{area_mm2:0}}}))};
 const buf=new ArrayBuffer(134),dv=new DataView(buf);dv.setUint32(80,1,true);[0,0,0,1,0,0,0,1,0].forEach((v,i)=>dv.setFloat32(96+i*4,v,true));
 const fetch=async(url,opt)=>{if(opt?.method==='POST'){postLog.push([url,JSON.parse(opt.body)]);if(url==='/api/render')phase='render';return {ok:true,json:async()=>({job:'a'.repeat(32)})}}if(url.includes('status.json'))return {ok:true,json:async()=>phase==='build'?{state:'ready',result:report}:{state:'rendered',result:report,render_quality:'studio',render_explosion_mm:28}};return {ok:true,arrayBuffer:async()=>buf}};
 const c=vm.createContext({window:{},location:{protocol:offline?'file:':'http:'},document:doc,PortaViewer:{...PV,Viewer},fetch,setTimeout,clearTimeout,console,URL,Blob});vm.runInContext(source,c);
 return {byId,scope,views,postLog,getMeshes:()=>lastMeshes,getExplosion:()=>lastExplosion};
}
const wait=()=>new Promise(r=>setTimeout(r,30));
(async()=>{
 const app=buildContext(),d=app.byId;
 assert.equal(new Set(app.getMeshes()[0].ids).size,43);assert(d.layoutDetails.hidden);assert(!d.build.disabled);
 await app.scope[1].event('click');assert.equal(new Set(app.getMeshes()[0].ids).size,22);
 d.mode.value='solid';await d.mode.event('change');assert.equal(new Set(app.getMeshes()[0].ids).size,4);assert(d.scopeBlock.hidden);assert(!d.tolBlock.hidden);
 d.mode.value='rounded';await d.mode.event('change');await app.scope[2].event('click');assert.equal(new Set(app.getMeshes()[0].ids).size,43);
 await d.build.event('click');await wait();assert.equal(app.postLog[0][0],'/api/rounded');assert.equal(app.postLog[0][1].both_hands,true);console.log('build status',d.statusTitle.textContent,d.statusText.textContent);assert.equal(d.statusTitle.textContent,'Native CAD ready');assert(!d.cadTab.disabled);assert.equal(app.getMeshes().length,3);assert.equal(d.downloads.children.length,9);
 d.explode.value='32';await d.explode.event('input');assert.equal(app.getExplosion(),32);
 await d.render.event('click');await wait();assert.equal(app.postLog[1][0],'/api/render');assert.equal(app.postLog[1][1].explosion,32);assert(!d.studioTab.disabled);assert.equal(d.statusTitle.textContent,'Studio render ready');
 await d.seamGap.event('change');assert(d.cadTab.disabled);assert(d.render.disabled);assert.equal(d.statusTitle.textContent,'Layout preview ready');
 const local=buildContext(true);assert(local.byId.build.disabled&&local.byId.render.disabled);assert.equal(local.byId.statusTitle.textContent,'Offline layout preview');
 console.log('Actual app interaction: nominal 42/right 21/fixed solid 3, mode and scope disclosure, rounded build contract, actual-part downloads, immutable exploded state, render contract, invalidation and offline guard (mock DOM/network).');
})().catch(e=>{console.error(e);process.exit(1)})
