// Real checked-in Viewer and real generated STL buffers. GL recorder is a test
// double, not a browser/GPU raster; independent native_visibility.cpp covers depth.
const assert=require('assert'),fs=require('fs'),v=require('../viewer.js');
const scene=JSON.parse(fs.readFileSync(process.argv[2]));let q=[],frames=[],draws=0,uploads=0,depth=false,clears=0,yawUniforms=0;
global.requestAnimationFrame=cb=>{q.push(cb);return q.length};
function flush(){while(q.length){const f=q.shift();draws=0;f();frames.push(draws)}}
const consts={VERTEX_SHADER:1,FRAGMENT_SHADER:2,COMPILE_STATUS:3,LINK_STATUS:4,DEPTH_TEST:5,LEQUAL:6,CULL_FACE:7,ARRAY_BUFFER:8,STATIC_DRAW:9,FLOAT:10,TRIANGLES:11,COLOR_BUFFER_BIT:16,DEPTH_BUFFER_BIT:32};
const gl={...consts,createShader:()=>({}),shaderSource(){},compileShader(){},getShaderParameter:()=>true,createProgram:()=>({}),attachShader(){},linkProgram(){},getProgramParameter:()=>true,useProgram(){},getAttribLocation:()=>1,getUniformLocation:(_,n)=>n,enable(x){if(x===5)depth=true},depthFunc(x){assert.equal(x,6)},disable(){},clearColor(){},createBuffer:()=>({}),deleteBuffer(){},bindBuffer(){},bufferData(){uploads++},viewport(){},clear(x){assert.equal(x,48);clears++},uniformMatrix4fv(){},enableVertexAttribArray(){},vertexAttribPointer(){},uniform3fv(){},uniform2f(){yawUniforms++},drawArrays(a,b,c){assert.equal(a,11);assert(c>0);draws++}};
let listeners={};const canvas={width:0,height:0,getContext:k=>k==='webgl'?gl:null,getBoundingClientRect:()=>({width:1000,height:700}),addEventListener:(n,f)=>listeners[n]=f,setPointerCapture(){},classList:{add(){},remove(){}}};
let state;const viewer=new v.Viewer(canvas,s=>state=s);flush();
const assets=new Map(),meshes=scene.instances.map(p=>{if(!assets.has(p.mesh_file)){const b=fs.readFileSync(p.mesh_file);assets.set(p.mesh_file,v.parseSTL(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),'native',p.rgb.map(x=>x/255)))}return {...assets.get(p.mesh_file),part:p.hand,offset:p.translation_mm,yaw:p.rotation_xyz_deg[2],id:p.id}});
viewer.setMeshes(meshes,true);flush();const initialUploads=uploads,initialYaw=viewer.yaw,initialPitch=viewer.pitch;
assert.equal(initialUploads,assets.size);assert.equal(frames.at(-1),meshes.length);assert(depth);assert.equal(viewer.buffers.size,assets.size);
listeners.pointerdown({clientX:400,clientY:350,pointerId:1});
for(let i=0;i<36;i++){listeners.pointermove({clientX:400+i*17,clientY:350+(i%6)*6});flush();assert.equal(frames.at(-1),meshes.length);assert.equal(uploads,initialUploads)}
listeners.pointerup({});listeners.wheel({deltaY:-350,preventDefault(){}});flush();assert.equal(frames.at(-1),meshes.length);
listeners.keydown({key:'ArrowLeft',preventDefault(){}});flush();viewer.preset('top');flush();viewer.preset('iso');flush();viewer.preset('front');flush();viewer.preset('fit');flush();
assert.equal(uploads,initialUploads);assert.equal(viewer.meshes.length,meshes.length);assert(depth);assert(yawUniforms>=meshes.length*36);assert(clears>=40);
console.log(JSON.stringify({scope:'Actual native STL mesh buffers and real Viewer pointer/wheel/key interactions. GL recorder, not browser screenshot; independent CPU depth raster separate.',caps:scene.instances.filter(x=>x.role==='cap').length,actual_instances:meshes.length,shared_buffers:assets.size,uploads,orbit_moves:36,frames:frames.length,all_instances_drawn_each_orbit:true,depth_test_enabled:depth,color_and_depth_clear_every_frame:true,yaw_transform_uniform_calls:yawUniforms,buffer_uploads_during_orbit:uploads-initialUploads},null,2));
