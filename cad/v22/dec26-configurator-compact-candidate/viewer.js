/* Dependency-free viewport: GPU depth buffer, true STL triangles, immutable
 * source vertices, no painter sort. Pure geometry/math exports for tests. */
(function(root){
'use strict';
const add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,s)=>a.map(v=>v*s);
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const unit=a=>{const n=Math.hypot(...a);return n>1e-12?mul(a,1/n):[0,0,1]};
const palette={body:[.16,.34,.40],cap:[.76,.83,.78],center:[.28,.34,.40],actual:[.28,.60,.65]};
function boundsOf(data){let b=[Infinity,-Infinity,Infinity,-Infinity,Infinity,-Infinity];for(let i=0;i<data.length;i+=9)for(let j=0;j<3;j++){b[2*j]=Math.min(b[2*j],data[i+j]);b[2*j+1]=Math.max(b[2*j+1],data[i+j])}return b}
function builder(part='proxy'){
 const data=[],ids=[];
 function tri(a,b,c,col,id=0,n=null){n=n||unit(cross(sub(b,a),sub(c,a)));for(const p of [a,b,c]){data.push(...p,...n,...col);ids.push(id)}}
 function quad(a,b,c,d,col,id=0){tri(a,b,c,col,id);tri(a,c,d,col,id)}
 return {tri,quad,finish(){const arr=new Float32Array(data);return {data:arr,ids:new Uint16Array(ids),bounds:boundsOf(arr),count:arr.length/9,part,offset:[0,0,0]}}}
}
function ring(w,r,z,cx=0,cy=0,angle=0){
 const out=[],h=w/2,c=Math.cos(angle),s=Math.sin(angle);
 // CCW rounded-square perimeter, true circular quarter-arc samples.
 for(const [sx,sy,a0] of [[1,1,0],[-1,1,90],[-1,-1,180],[1,-1,270]])for(let j=0;j<5;j++){
  const a=(a0+j*22.5)*Math.PI/180,x=sx*(h-r)+r*Math.cos(a),y=sy*(h-r)+r*Math.sin(a);
  out.push([cx+x*c-y*s,cy+x*s+y*c,z])
 }return out
}
function addCap(b,k,id){const z=Number(k.z??0)+10.1,angle=(k.rotation??0)*Math.PI/180;
 const lo=ring(18,4,z,k.x,k.y,angle),hi=ring(14.5,6,z+5.65,k.x,k.y,angle),mid=[k.x,k.y,z+5.65],bottom=[k.x,k.y,z];
 for(let i=0;i<lo.length;i++){const j=(i+1)%lo.length;b.quad(lo[i],lo[j],hi[j],hi[i],palette.cap,id);b.tri(mid,hi[i],hi[j],palette.cap,id);b.tri(bottom,lo[j],lo[i],palette.cap,id)}
}
function signedArea(ps){return ps.reduce((s,p,i)=>{let q=ps[(i+1)%ps.length];return s+p[0]*q[1]-q[0]*p[1]},0)/2}
const cross2=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
function triangulate(ps){if(signedArea(ps)<0)ps=ps.slice().reverse();let list=ps.map((_,i)=>i),out=[],guard=0;
 while(list.length>3&&guard++<1000){let found=false;for(let j=0;j<list.length;j++){let i=list[(j+list.length-1)%list.length],k=list[j],l=list[(j+1)%list.length],a=ps[i],b=ps[k],c=ps[l];if(cross2(a,b,c)<=1e-9)continue;
 if(list.some(m=>m!==i&&m!==k&&m!==l&&cross2(a,b,ps[m])>=-1e-9&&cross2(b,c,ps[m])>=-1e-9&&cross2(c,a,ps[m])>=-1e-9))continue;
 out.push([i,k,l]);list.splice(j,1);found=true;break}if(!found)throw Error('Non-simple preview polygon')}
 out.push(list);return {ps,triangles:out}
}
function prism(b,ps,z0,z1,col=palette.body,id=0){const t=triangulate(ps),v=t.ps.map(p=>[...p,z0]),w=t.ps.map(p=>[...p,z1]);for(const [a,c,d] of t.triangles){b.tri(w[a],w[c],w[d],col,id);b.tri(v[a],v[d],v[c],col,id)}for(let i=0;i<v.length;i++){let j=(i+1)%v.length;b.quad(v[i],v[j],w[j],w[i],col,id)}}
function proxyKeys(keys){let b=builder('layout');if(!keys.length)return b.finish();const l=Math.min(...keys.map(k=>k.x))-13,r=Math.max(...keys.map(k=>k.x))+13,m=Math.min(...keys.map(k=>k.y))-13,n=Math.max(...keys.map(k=>k.y))+13,z=Math.min(...keys.map(k=>k.z??0));prism(b,[[l,m],[r,m],[r,n],[l,n]],z+3.35,z+8.35);keys.forEach((k,i)=>addCap(b,k,i+1));return b.finish()}
function proxyStock(halfWidth=180){const w=halfWidth,a=w-70,c=w-85;let b=builder('stock');prism(b,[[-w,77],[w,77],[w,-108],[a,-108],[c,-48],[-c,-48],[-a,-108],[-w,-108]],0,23);return b.finish()}
function stockOutline(halfWidth,backY){const w=halfWidth,a=w-70,c=w-85;return [[-w,backY],[w,backY],[w,-108],[a,-108],[c,-48],[-c,-48],[-a,-108],[-w,-108]]}
function clipSide(ps,side){if(side==='both')return ps;const sign=side==='left'?-1:1,out=[];let prev=ps[ps.length-1],inside=sign*prev[0]>=0;for(const curr of ps){const next=sign*curr[0]>=0;if(next!==inside){const t=-prev[0]/(curr[0]-prev[0]);out.push([0,prev[1]+t*(curr[1]-prev[1])])}if(next)out.push(curr);prev=curr;inside=next}return out}
function proxyFamily(keys,spec,side='both'){const b=builder('layout');const outline=clipSide(stockOutline(spec.halfWidth,spec.backY),side);prism(b,outline,3.35,8.35);keys.forEach((k,i)=>addCap(b,k,i+1));return b.finish()}
function proxyIndependent(keys,outlines){const b=builder('layout');prism(b,outlines.left,3.35,8.35);prism(b,outlines.right,3.35,8.35);keys.forEach((k,i)=>addCap(b,k,i+1));return b.finish()}
function parseSTL(buffer,part='actual'){const v=new DataView(buffer);if(v.byteLength<84)throw Error('Empty STL');const n=v.getUint32(80,true);if(v.byteLength!==84+n*50)throw Error('Expected binary STL');const data=new Float32Array(n*27),color=part==='center'?palette.center:palette.actual;let i=0;
 for(let t=0;t<n;t++){let off=84+t*50,pts=[0,1,2].map(j=>[0,1,2].map(k=>v.getFloat32(off+12+j*12+k*4,true))),normal=unit(cross(sub(pts[1],pts[0]),sub(pts[2],pts[0])));for(const p of pts){data.set([...p,...normal,...color],i);i+=9}}
 return {data,bounds:boundsOf(data),count:n*3,part,offset:[0,0,0]}
}
function unionBounds(meshes){let b=[Infinity,-Infinity,Infinity,-Infinity,Infinity,-Infinity];for(const m of meshes)for(let j=0;j<3;j++){b[2*j]=Math.min(b[2*j],m.bounds[2*j]+(m.offset?.[j]??0));b[2*j+1]=Math.max(b[2*j+1],m.bounds[2*j+1]+(m.offset?.[j]??0))}
 return b.every(Number.isFinite)?b:[-10,10,-10,10,0,20]}
function matMul(a,b){let c=new Float64Array(16);for(let col=0;col<4;col++)for(let row=0;row<4;row++)for(let k=0;k<4;k++)c[col*4+row]+=a[k*4+row]*b[col*4+k];return c}
function vecMat(m,p){return [0,1,2,3].map(i=>m[i]*p[0]+m[4+i]*p[1]+m[8+i]*p[2]+m[12+i]*(p[3]??1))}
function viewMatrix(eye,target,yaw){const z=unit(sub(eye,target)),x=[-Math.sin(yaw),Math.cos(yaw),0],y=cross(z,x);return [x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-dot(x,eye),-dot(y,eye),-dot(z,eye),1]}
function ortho(l,r,b,t,n,f){return [2/(r-l),0,0,0,0,2/(t-b),0,0,0,0,-2/(f-n),0,-(r+l)/(r-l),-(t+b)/(t-b),-(f+n)/(f-n),1]}
function camera(bounds,yaw,pitch,zoom,aspect){
 const center=[0,1,2].map(j=>(bounds[2*j]+bounds[2*j+1])/2),radius=Math.max(10,Math.hypot(...[0,1,2].map(j=>bounds[2*j+1]-bounds[2*j]))/2);
 const dir=[Math.cos(pitch)*Math.cos(yaw),Math.cos(pitch)*Math.sin(yaw),Math.sin(pitch)],distance=radius*4+10,eye=add(center,mul(dir,distance));
 // Bounding sphere fit stays fixed through orbit: no apparent jumping/clipping.
 const vertical=radius*2.34/zoom*Math.max(1,1/aspect),horizontal=vertical*aspect;
 const V=viewMatrix(eye,center,yaw),P=ortho(-horizontal/2,horizontal/2,-vertical/2,vertical/2,1,distance+radius*4+20);
 return {matrix:matMul(P,V),center,radius}
}
function project(m,p,width,height){const q=vecMat(m,p);return [(q[0]/q[3]+1)*width/2,(1-q[1]/q[3])*height/2,q[2]/q[3]]}
const vertex=`attribute vec3 aPosition;attribute vec3 aNormal;attribute vec3 aColor;uniform mat4 uVP;uniform vec3 uOffset;varying vec3 vNormal;varying vec3 vColor;void main(){gl_Position=uVP*vec4(aPosition+uOffset,1.0);vNormal=aNormal;vColor=aColor;}`;
const frag=`precision mediump float;varying vec3 vNormal;varying vec3 vColor;void main(){vec3 n=normalize(vNormal);float key=max(dot(n,normalize(vec3(-.5,-.65,1.0))),0.0);float fill=max(dot(n,normalize(vec3(.8,.4,.5))),0.0);float rim=max(dot(n,normalize(vec3(.1,.8,1.0))),0.0);float light=.42+.46*key+.18*fill+.10*rim;gl_FragColor=vec4(min(vColor*light,vec3(1.0)),1.0);}`;
class Viewer{
 constructor(canvas,onState=()=>{}){
  this.canvas=canvas;this.onState=onState;this.meshes=[];this.bounds=[-10,10,-10,10,0,20];this.yaw=-Math.PI/3;this.pitch=.88;this.zoom=1;this.explosion=0;this.frame=0;
  this.gl=canvas.getContext('webgl',{alpha:true,antialias:true,depth:true,preserveDrawingBuffer:false})||canvas.getContext('experimental-webgl',{alpha:true,antialias:true,depth:true});
  this.supported=!!this.gl;
  if(this.gl){const g=this.gl,compile=(type,src)=>{const shader=g.createShader(type);g.shaderSource(shader,src);g.compileShader(shader);if(!g.getShaderParameter(shader,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(shader));return shader};this.program=g.createProgram();g.attachShader(this.program,compile(g.VERTEX_SHADER,vertex));g.attachShader(this.program,compile(g.FRAGMENT_SHADER,frag));g.linkProgram(this.program);if(!g.getProgramParameter(this.program,g.LINK_STATUS))throw Error(g.getProgramInfoLog(this.program));g.useProgram(this.program);this.attrs=['aPosition','aNormal','aColor'].map(n=>g.getAttribLocation(this.program,n));this.vp=g.getUniformLocation(this.program,'uVP');this.off=g.getUniformLocation(this.program,'uOffset');g.enable(g.DEPTH_TEST);g.depthFunc(g.LEQUAL);g.disable(g.CULL_FACE);g.clearColor(0,0,0,0)}else{this.ctx=canvas.getContext('2d')}
  let drag=null;
  canvas.addEventListener('pointerdown',e=>{drag=[e.clientX,e.clientY];canvas.setPointerCapture?.(e.pointerId);canvas.classList.add('dragging')});
  canvas.addEventListener('pointermove',e=>{if(!drag||!this.supported)return;this.yaw+=(e.clientX-drag[0])*.008;this.pitch=Math.max(.18,Math.min(Math.PI/2-.001,this.pitch+(e.clientY-drag[1])*.007));drag=[e.clientX,e.clientY];this.requestDraw()});
  const end=()=>{drag=null;canvas.classList.remove('dragging')};canvas.addEventListener('pointerup',end);canvas.addEventListener('pointercancel',end);canvas.addEventListener('lostpointercapture',end);
  canvas.addEventListener('wheel',e=>{e.preventDefault();this.zoom=Math.max(.4,Math.min(5,this.zoom*Math.exp(-e.deltaY*.0012)));this.requestDraw()},{passive:false});
  canvas.addEventListener('keydown',e=>{if(['ArrowLeft','ArrowRight','ArrowUp','ArrowDown'].includes(e.key)){e.preventDefault();if(e.key==='ArrowLeft')this.yaw-=.1;if(e.key==='ArrowRight')this.yaw+=.1;if(e.key==='ArrowUp')this.pitch=Math.min(Math.PI/2-.001,this.pitch+.1);if(e.key==='ArrowDown')this.pitch=Math.max(.18,this.pitch-.1);this.requestDraw()}});
  if(typeof ResizeObserver!=='undefined')new ResizeObserver(()=>this.resize()).observe(canvas);else if(typeof window!=='undefined')window.addEventListener('resize',()=>this.resize());
  this.resize()
 }
 resize(){const r=this.canvas.getBoundingClientRect(),d=Math.min(root.devicePixelRatio||1,2),w=Math.max(2,Math.round(r.width*d)),h=Math.max(2,Math.round(r.height*d));if(this.canvas.width!==w||this.canvas.height!==h){this.canvas.width=w;this.canvas.height=h;this.requestDraw()}}
 setMeshes(meshes,fit=true){if(this.gl)for(const m of this.meshes)if(m.buffer)this.gl.deleteBuffer(m.buffer);this.meshes=meshes.filter(m=>m.count>0).map(m=>({...m,offset:[...(m.offset||[0,0,0])]}));if(this.gl){for(const m of this.meshes){m.buffer=this.gl.createBuffer();this.gl.bindBuffer(this.gl.ARRAY_BUFFER,m.buffer);this.gl.bufferData(this.gl.ARRAY_BUFFER,m.data,this.gl.STATIC_DRAW)}}this.bounds=unionBounds(this.meshes);if(fit)this.zoom=1;this.requestDraw()}
 setExplosion(mm){for(const m of this.meshes)m.offset=[m.part==='left'?-mm:m.part==='right'?mm:0,0,0];this.bounds=unionBounds(this.meshes);this.requestDraw()}
 preset(name){if(name==='top'){this.yaw=-Math.PI/2;this.pitch=Math.PI/2-.001}else if(name==='front'){this.yaw=-Math.PI/2;this.pitch=.18}else if(name==='iso'){this.yaw=-Math.PI/3;this.pitch=.88}else if(name==='fit')this.zoom=1;this.requestDraw()}
 requestDraw(){if(this.frame)return;this.frame=(root.requestAnimationFrame||((f)=>setTimeout(f,0)))(()=>{this.frame=0;this.draw()})}
 draw(){const c=this.canvas,cam=camera(this.bounds,this.yaw,this.pitch,this.zoom,c.width/c.height);if(this.gl){const g=this.gl;g.viewport(0,0,c.width,c.height);g.clear(g.COLOR_BUFFER_BIT|g.DEPTH_BUFFER_BIT);g.useProgram(this.program);g.uniformMatrix4fv(this.vp,false,new Float32Array(cam.matrix));for(const m of this.meshes){g.bindBuffer(g.ARRAY_BUFFER,m.buffer);for(let i=0;i<3;i++){g.enableVertexAttribArray(this.attrs[i]);g.vertexAttribPointer(this.attrs[i],3,g.FLOAT,false,36,i*12)}g.uniform3fv(this.off,m.offset);g.drawArrays(g.TRIANGLES,0,m.count)}}else if(this.ctx){const ctx=this.ctx;ctx.clearRect(0,0,c.width,c.height);ctx.fillStyle='#88b5be';ctx.font='14px system-ui';ctx.fillText('WebGL unavailable · top-down fallback only',14,22);if(this.meshes.some(m=>!['layout','stock'].includes(m.part))){ctx.fillText('Actual CAD requires WebGL. Download the generated CAD files.',14,45);this.onState({yaw:this.yaw,pitch:this.pitch,zoom:this.zoom,supported:false,triangles:this.meshes.reduce((s,m)=>s+m.count/3,0)});return}const top=camera(this.bounds,-Math.PI/2,Math.PI/2-.001,this.zoom,c.width/c.height).matrix;for(const m of this.meshes)for(let i=0;i<m.data.length;i+=27){if(m.data[i+5]<.9)continue;ctx.beginPath();for(let j=0;j<3;j++){const o=i+j*9,p=project(top,add(Array.from(m.data.slice(o,o+3)),m.offset),c.width,c.height);j?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1]);ctx.fillStyle='rgb('+Array.from(m.data.slice(o+6,o+9)).map(v=>Math.round(v*255)).join(',')+')'}ctx.closePath();ctx.fill()}}
 this.onState({yaw:this.yaw,pitch:this.pitch,zoom:this.zoom,supported:this.supported,triangles:this.meshes.reduce((s,m)=>s+m.count/3,0)})
 }
}
const api={Viewer,proxyKeys,proxyStock,proxyFamily,proxyIndependent,stockOutline,parseSTL,unionBounds,camera,project,triangulate,palette};root.PortaViewer=api;if(typeof module!=='undefined')module.exports=api
})(typeof globalThis!=='undefined'?globalThis:this);
