/* Native family layout contract from original dimension equations.
 * Non-original variants remain preview-only until native route proof is enabled.
 * Nominal owner dimensions; exact comparisons with family Python source required.
 */
(function(root){
 const nominal={pitch:19,shoulder_gap:140,cluster_yaw:6,thumb_offset:5,inner_yaw:-8,outer_yaw:8};
 const specs={
  original42:{label:'42 · Original',keys:42,columns:6,rows:3,halfWidth:180,backY:77,wristCenterX:135,enabled:true},
  wide36:{label:'36 · Full width',keys:36,columns:5,rows:3,halfWidth:180,backY:77,wristCenterX:135,outwardOffset:9.5,enabled:true},
  narrow36:{label:'36 · Narrow',keys:36,columns:5,rows:3,halfWidth:161,backY:77,wristCenterX:116,enabled:true},
  compact36:{label:'36 · Compact candidate',keys:36,columns:5,rows:3,halfWidth:144.5,backY:77,wristCenterX:99.5,outwardOffset:-16.5,enabled:false,candidate:true},
  split36:{label:'36 · Standalone',keys:36,columns:5,rows:3,halfWidth:161,backY:77,wristCenterX:116,enabled:true,standaloneOnly:true},
  extended54:{label:'54 · Extended',keys:54,columns:6,rows:4,halfWidth:180,backY:96,wristCenterX:135,enabled:true}
 };
 function layout(name,outwardOffset=null,mode="joined"){
  if(mode==='split'&&(name==='wide36'||name==='narrow36'||name==='compact36'))name='split36';const p=nominal,f=specs[name];if(!f)throw Error('Unknown family');
  const right=[],stagger=[0,0,8,4,-10,-10],order=[2,3,1,0,5,4].filter(i=>i<f.columns);
  const rot=(x,y,d)=>{const a=d*Math.PI/180;return [x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a)]};
  const append=(x,y,d=0,profile='standard')=>{const [rx,ry]=rot(x,y,p.cluster_yaw);right.push({x:rx+(f.outwardOffset!==undefined?(outwardOffset??f.outwardOffset):0),y:ry,z:0,rotation:p.cluster_yaw+d,mirror_x:false,profile})};
  for(let row=f.rows-1;row>=0;row--)for(const col of order)append(p.shoulder_gap/2+col*p.pitch,row*p.pitch+stagger[col]);
  const mid=p.shoulder_gap/2+p.thumb_offset,y=-p.pitch;
  for(const [sign,d] of [[1,p.inner_yaw],[0,0],[-1,p.outer_yaw]]){let x=mid+sign*p.pitch,px=x-sign*10,py=y-10,Y=y;if(d){const [u,v]=rot(x-px,y-py,d);x=px+u;Y=py+v}append(x,Y,d,'saddle')}
  if(mode==='split'){const offset=f.outwardOffset===undefined?0:(outwardOffset??f.outwardOffset);for(const k of right){const [x,y]=rot(k.x-offset,k.y,-p.cluster_yaw);k.x=x;k.y=y;k.rotation-=p.cluster_yaw}}
  return {right,left:right.map(k=>({...k,x:-k.x,rotation:-k.rotation,mirror_x:false}))}
 }
 function spec(name){const f=specs[name];return {...f,width:2*f.halfWidth,depth:f.backY+108,pitch:nominal.pitch}}
 const sourceSplit={"split36":{"right":[[52.0,57.78],[90.0,65.78],[126.0,65.78],[145.0,61.78],[164.0,47.779999999999994],[164.0,-108],[94.0,-108],[79.0,-48],[35.16344848625836,-48],[35.16344848625836,5.779999999999999],[51.999999999999986,25.78]],"insideX":35.16344848625836,"halfWidth":128.83655151374165,"depth":173.78,"backY":65.78,"margin":8.0,"innerPath":[[35.16344848625836,-48],[35.16344848625836,5.779999999999999],[51.999999999999986,25.78],[51.999999999999986,57.78]],"rearPath":[[52.0,57.78],[90.0,65.78],[126.0,65.78],[145.0,61.78],[164.0,47.779999999999994]]},"original42":{"right":[[52.0,57.78],[90.0,65.78],[126.0,65.78],[145.0,61.78],[183.0,47.78],[183.0,-108],[113.0,-108],[98.0,-48],[35.16344848625836,-48],[35.16344848625836,5.779999999999999],[51.999999999999986,25.78]],"insideX":35.16344848625836,"halfWidth":147.83655151374165,"depth":173.78,"backY":65.78,"margin":8.0,"innerPath":[[35.16344848625836,-48],[35.16344848625836,5.779999999999999],[51.999999999999986,25.78],[51.999999999999986,57.78]],"rearPath":[[52.0,57.78],[90.0,65.78],[126.0,65.78],[145.0,61.78],[183.0,47.78]]},"extended54":{"right":[[52.0,76.78],[90.0,84.78],[126.0,84.78],[145.0,80.77999999999999],[183.0,66.78],[183.0,-108],[113.0,-108],[98.0,-48],[35.16344848625836,-48],[35.16344848625836,5.779999999999999],[51.999999999999986,25.78]],"insideX":35.16344848625836,"halfWidth":147.83655151374165,"depth":192.78,"backY":84.78,"margin":8.0,"innerPath":[[35.16344848625836,-48],[35.16344848625836,5.779999999999999],[51.999999999999986,25.78],[51.999999999999986,76.78]],"rearPath":[[52.0,76.78],[90.0,84.78],[126.0,84.78],[145.0,80.77999999999999],[183.0,66.78]]}};
 function splitOutline(name,offset=null){const q=sourceSplit[(name==='wide36'||name==='narrow36'||name==='compact36')?'split36':name];if(!q)throw Error('Unsupported standalone family');return {...q,left:q.right.map(p=>[-p[0],p[1]])}}
function arrangedSplit(name,offset=null,spacing=0,yaw=0){
 const raw=layout(name,offset,'split'),o=splitOutline(name,offset),turn=(x,y,hand)=>{const sign=hand==='right'?1:-1,anchor=sign*70,a=sign*yaw*Math.PI/180,c=Math.cos(a),s=Math.sin(a);return [anchor+(x-anchor)*c-y*s+sign*spacing/2,(x-anchor)*s+y*c]};
 const keys=[],outline={...o};
 for(const hand of ['left','right']){for(const k of raw[hand]){const [x,y]=turn(k.x,k.y,hand);keys.push({...k,x,y,rotation:k.rotation+(hand==='right'?yaw:-yaw)})}outline[hand]=o[hand].map(([x,y])=>turn(x,y,hand))}
 return {keys,outline};
}
const api={layout,spec,specs,splitOutline,arrangedSplit};root.PortaFamilies=api;if(typeof module!=='undefined')module.exports=api
})(typeof globalThis!=='undefined'?globalThis:this);
