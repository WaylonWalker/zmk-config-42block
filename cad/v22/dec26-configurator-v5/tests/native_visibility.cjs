// Emit exact actual native mesh instance poses and orbit matrices. No proxy rings.
const fs=require('fs'),path=require('path'),v=require('../viewer.js');
const scene=JSON.parse(fs.readFileSync(process.argv[2]));
const assets=new Map(),meshes=[];
for(const p of scene.instances){
 if(!assets.has(p.mesh_file)){const b=fs.readFileSync(p.mesh_file);assets.set(p.mesh_file,v.parseSTL(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),'actual',p.rgb.map(x=>x/255)))}
 meshes.push({...assets.get(p.mesh_file),asset:p.mesh_file,id:p.role==='cap'?meshes.filter(x=>x.id>0).length+1:0,offset:p.translation_mm,yaw:p.rotation_xyz_deg[2]})
}
const b=v.unionBounds(meshes),width=640,height=400;let lines=[meshes.length.toString()];
for(const m of meshes)lines.push([m.id,m.asset,...m.offset,m.yaw].join(' '));
let poses=[];for(const yaw of [-Math.PI/2,0,Math.PI/2,Math.PI])for(const pitch of [.88,1.25,Math.PI/2-.001])poses.push([yaw,pitch]);
lines.push(poses.length+' '+width+' '+height);
for(const [y,p]of poses){const m=v.camera(b,y,p,1,width/height).matrix;lines.push([y,p,...m].join(' '))}
fs.writeFileSync(process.argv[3],lines.join('\n')+'\n');
console.log('Actual native',scene.instances.length,'instances',assets.size,'shared assets',meshes.filter(x=>x.id>0).length,'cap instances',poses.length,'orbits');
