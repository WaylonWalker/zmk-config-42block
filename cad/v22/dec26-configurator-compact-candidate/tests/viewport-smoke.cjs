const assert=require('node:assert/strict'),PV=require('../viewer.js');
for(const n of [6,21,42]){
 const keys=Array.from({length:n},(_,i)=>({x:(i%6)*19.05,y:Math.floor(i/6)*19.05,z:0,rotation:6})),mesh=PV.proxyKeys(keys),bounds=PV.unionBounds([mesh]);
 assert.equal(new Set(mesh.ids).size,n+1);
 for(const yaw of [0,Math.PI/4,Math.PI/2,Math.PI,3*Math.PI/2])for(const pitch of [.2,.5,.8,1.2,Math.PI/2-.001]){
  const c=PV.camera(bounds,yaw,pitch,1,1.6);
  for(let i=0;i<mesh.data.length;i+=9){const p=PV.project(c.matrix,Array.from(mesh.data.slice(i,i+3)),600,360);assert(p.every(Number.isFinite));assert(p[0]>=-1&&p[0]<=601&&p[1]>=-1&&p[1]<=361&&p[2]>=-1&&p[2]<=1)}
 }
 console.log(n,'cap IDs and fitted frustum passed across 25 camera poses')
}
const calls=[];let obj=0;
const gl={DEPTH_TEST:2929,LEQUAL:515,CULL_FACE:2884,COLOR_BUFFER_BIT:16384,DEPTH_BUFFER_BIT:256,ARRAY_BUFFER:34962,STATIC_DRAW:35044,TRIANGLES:4,FLOAT:5126,VERTEX_SHADER:35633,FRAGMENT_SHADER:35632,COMPILE_STATUS:35713,LINK_STATUS:35714};
for(const k of ['shaderSource','compileShader','attachShader','linkProgram','useProgram','clearColor','deleteBuffer','bindBuffer','bufferData','viewport','uniformMatrix4fv','enableVertexAttribArray','vertexAttribPointer','uniform3fv'])gl[k]=(...x)=>calls.push([k,...x]);
for(const k of ['enable','depthFunc','disable','clear','drawArrays'])gl[k]=(...x)=>calls.push([k,...x]);
for(const k of ['createShader','createProgram','createBuffer','getAttribLocation','getUniformLocation'])gl[k]=()=>++obj;
gl.getShaderParameter=gl.getProgramParameter=()=>true;
const canvas={width:600,height:360,getContext:()=>gl,getBoundingClientRect:()=>({width:600,height:360}),classList:{add(){},remove(){}},addEventListener(){}};
global.requestAnimationFrame=()=>1;
const v=new PV.Viewer(canvas), mesh=PV.proxyKeys([{x:0,y:0,z:0,rotation:0},{x:20,y:0,z:0,rotation:0}]);v.setMeshes([mesh]);const copy=Array.from(mesh.data);
v.draw();assert(calls.some(x=>x[0]==='enable'&&x[1]===gl.DEPTH_TEST));assert(calls.some(x=>x[0]==='depthFunc'&&x[1]===gl.LEQUAL));assert(calls.some(x=>x[0]==='clear'&&x[1]===(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT)));assert(calls.some(x=>x[0]==='drawArrays'&&x[1]===gl.TRIANGLES&&x[3]===mesh.count));assert.deepEqual(Array.from(mesh.data),copy);
console.log('Actual viewer GL API: DEPTH_TEST, LEQUAL, both buffers cleared, all native mesh triangles drawn, source coordinates unchanged (mock GL).')
