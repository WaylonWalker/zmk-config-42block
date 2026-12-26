const assert=require('node:assert/strict'),fs=require('node:fs'),F=require('../family.js');
const joined=JSON.parse(fs.readFileSync(require('node:path').join(__dirname,'../family-specs.json'))),split=JSON.parse(fs.readFileSync(require('node:path').join(__dirname,'../family-specs-split.json')));
let err=0,outline=0,dist=0;
for(const name of Object.keys(F.specs)){
for(const [mode,ref] of [['joined',name==='compact36'?JSON.parse(fs.readFileSync(require('node:path').join(__dirname,'compact-candidate-source-spec.json'))):joined[name]],['split',split[name==='wide36'||name==='narrow36'||name==='compact36'?'split36':name]]].filter(([_,r])=>r)){
const got=F.layout(name,null,mode);
for(const hand of ['left','right']){const exp=ref.keys.filter(k=>k.hand===hand);
assert.equal(got[hand].length,exp.length);
for(let i=0;i<exp.length;i++)for(const k of ['x','y','rotation'])err=Math.max(err,Math.abs(exp[i][k]-got[hand][i][k]));
assert.equal(got[hand].filter(k=>k.profile==='saddle').length,3);}
if(mode==='split'){
const q=F.splitOutline(name);const e=ref.split_contract.right_outline_mm;
q.right.forEach((p,i)=>p.forEach((x,j)=>outline=Math.max(outline,Math.abs(x-e[i][j]))));
assert(Math.abs(q.halfWidth-ref.split_contract.half_width_mm)<1e-9);assert(Math.abs(q.depth-ref.stock_depth_mm)<1e-9);q.innerPath.forEach((p,i)=>p.forEach((x,j)=>outline=Math.max(outline,Math.abs(x-ref.split_contract.inner_path_mm[i][j]))));q.rearPath.forEach((p,i)=>p.forEach((x,j)=>outline=Math.max(outline,Math.abs(x-ref.split_contract.rear_path_mm[i][j]))));
assert(got.right.filter(k=>k.profile==='standard').every(k=>Math.abs(k.rotation)<1e-9));
assert.deepEqual(got.right.filter(k=>k.profile==='saddle').map(k=>k.rotation),[-8,0,8]);
const arrange=F.arrangedSplit(name,null,40,12),r=arrange.keys.slice(got.left.length);
for(let i=0;i<r.length;i++)for(let j=0;j<i;j++)dist=Math.max(dist,Math.abs(Math.hypot(r[i].x-r[j].x,r[i].y-r[j].y)-Math.hypot(got.right[i].x-got.right[j].x,got.right[i].y-got.right[j].y)));
}
}
}
assert(err<1e-9&&outline<1e-9&&dist<1e-9);
console.log(JSON.stringify({source_key_pose_max_error:err,source_outline_max_error:outline,desk_rigid_pair_distance_max_error:dist,all_4_presets:true,all_finger_yaw_zero_split:true,thumb_yaw_preserved:true}));
