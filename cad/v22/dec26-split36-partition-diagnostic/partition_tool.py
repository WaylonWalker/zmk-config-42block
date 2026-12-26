"""Strict bounded spatial-cover diagnostics for saved source-native split36 pair.
No additional switch cuts. No full-body directional Boolean. No repair or tolerance relaxation.
"""
import argparse,hashlib,json,math,os,pathlib,resource,subprocess,sys,zipfile,itertools
P=pathlib.Path
PAIR_SHA='09301dbf1abeb473e7d0d97b80b516af4d3eb9a6a82f0defe44f55540d4049c5'
PREP_SHA='2eebc32c109e94f247f602aa25176e5afcf01f93566443d2fbcfb2be266e5932'
PREP_MANIFEST_SHA='2c08124be369ecfd977a87079ce8e15e87997a3b1940cd66b7e8328eb16a24dd'
SOURCE_COMMIT='292068269377e65fe2867020d0273df28f8c79d2'
SOURCE_DIGEST='0114ef866fce02d0d7aff636c6b6ff380fb9fa4ac74318eff362749de0c2260c'
def sha_bytes(b):return hashlib.sha256(b).hexdigest()
def sha(p):return sha_bytes(p.read_bytes())
def write(p,x):
    tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');tmp.replace(p)
def read(p):return json.loads(p.read_text())
def need(q,message):
    if not q:raise ValueError(message)
def load_inputs(pair,prep):
    need(sha(pair)==PAIR_SHA and sha(prep)==PREP_SHA,'wrong durable native archive SHA')
    with zipfile.ZipFile(pair) as z:
        need(z.testzip() is None,'pair archive CRC failed')
        report=json.loads(z.read('prepost-volume.json'))
        for f,h in report['files'].items():need(sha_bytes(z.read(f))==h,'native pair member SHA mismatch')
    with zipfile.ZipFile(prep) as z:
        need(z.testzip() is None,'prep archive CRC failed')
        raw=z.read('prepare/manifest.json');need(sha_bytes(raw)==PREP_MANIFEST_SHA,'wrong exact prep manifest')
        m=json.loads(raw)
        for row in m['generated_inputs']:
            b=z.read('prepare/'+row['path']);need(len(b)==row['bytes'] and sha_bytes(b)==row['sha256'],'prep native input hash failed')
    need(report['source_commit']==m['source_commit']==SOURCE_COMMIT and report['source_digest']==m['source_digest']==SOURCE_DIGEST and report['prepare_manifest_sha256']==PREP_MANIFEST_SHA,'source identity differs')
    need(m['source_only'] and m['preset']=='split36' and len(report['rows'])==6 and m['key_count']==36,'wrong partial native source scope')
    return report,m
def grid(lo,hi,origin,pitch):
    # Outward enclosure integers. Interior planes offset half pitch from exact source key anchor.
    seq=[lo]
    k=math.floor((lo-origin)/pitch)+1
    while origin+k*pitch<hi:
        v=origin+k*pitch
        if v>lo:seq.append(v)
        k+=1
    seq.append(hi)
    return seq
def plan(report,m):
    b0=report['before']['bounds_mm'];b1=report['after']['bounds_mm']
    lo=[math.floor(min(b0[i],b1[i]))-1 for i in range(3)]
    hi=[math.ceil(max(b0[i+3],b1[i+3]))+1 for i in range(3)]
    keys=[k for k in m['layout']['keys'] if k['hand']=='left'];pitch=m['layout']['layout_parameters']['pitch']
    need(pitch==19 and len(keys)==18,'unexpected source pitch/layout')
    center=next(k for k in keys if k['source_id']=='r0c2')
    # Integer source grid anchor, preserve actual source poses; rounded numerical .00000000000001 only for grid division.
    ox=round(center['x'],9)+pitch/2;oy=round(center['y'],9)+pitch/2
    xs=grid(lo[0],hi[0],ox,pitch);ys=grid(lo[1],hi[1],oy,pitch);zs=[lo[2],hi[2]]
    cells=[dict(id=f'X{i:02}Y{j:02}',index=[i,j],bounds_mm=[xs[i],ys[j],zs[0],xs[i+1],ys[j+1],zs[1]]) for i,j in itertools.product(range(len(xs)-1),range(len(ys)-1))]
    # First bounded control at solid palm, below all authored switch centers; no false whole-body proof.
    palm=next(c for c in cells if c['bounds_mm'][0]<-127<c['bounds_mm'][3] and c['bounds_mm'][1]<-80<c['bounds_mm'][4])
    guards=[]
    for i,k in enumerate(keys[:6]):
        # Exact documented source marker cylinder axis through original .05 mm topology marker; no pitch/hand shortcut.
        theta=math.radians(k['rotation']);x=-.635;y=3.81
        guards.append(dict(index=i+1,source_id=k['source_id'],pose=[k['x'],k['y'],k['rotation']],marker_world_xy=[k['x']+x*math.cos(theta)-y*math.sin(theta),k['y']+x*math.sin(theta)+y*math.cos(theta)],marker_radius_mm=.025,marker_z_mm=[2.35,2.60],expected_mm3=report['rows'][i]['marker_expected'],source_tool='actual committed lower-native-clipped.step at exact independent left pose'))
    result=dict(schema_version=1,scope='complete spatial cover of actual six-cut preexport BREP + delivered STEP; no final physical or whole-material claim until all partition/guard gates pass',source_commit=SOURCE_COMMIT,source_digest=SOURCE_DIGEST,pair_archive_sha256=PAIR_SHA,prep_archive_sha256=PREP_SHA,source_files=report['files'],source_prep_manifest_sha256=PREP_MANIFEST_SHA,original_failed_default_volume_gate_preserved=True,original_volumes={'before':report['before']['volumes_mm3'],'after':report['after']['volumes_mm3']},observed_native_bounds={'before':b0,'after':b1},cover_bounds_mm=lo+hi,grid={'pitch_mm':pitch,'source_anchor_key':center['source_id'],'x_planes_mm':xs,'y_planes_mm':ys,'z_planes_mm':zs},cells=cells,first_bounded_control_cell=palm['id'],guard_plan={'retained_source_markers':guards,'native_source_cavity':'for each of six exact posed V9a negative: intersect both actual bodies with clipped native tool, exact directional material difference; do not use guessed proxy cavity or roof','source_rounded_upper_well_and_rim':'exact prep well-tool/rim-tool mapped to source left hand. Compare material both ways, include existing original roof/top transition as represented by actual source-negative volume, not missing future electronics roof','source_complete_inner_strip':'committed guard_tool with actual split layout parameters; compare exact directional native material, no invented geometry'},budget={'one_cell_per_invocation':True,'wall_seconds_max':90,'address_space_gib_max':3,'cpu_seconds_max':75,'parallel':False},gate={'native_directional_material':'valid exact empty solids/faces/edges both directions in every cell','aggregate_adaptive_abs_limit_mm3':.001,'fixed_adaptive_tolerance':1e-8,'bounds_limit_mm':.0001,'no_old_gate_override':True},complete=False)
    check_cover(result);return result
def check_cover(p):
    g=p['grid'];xs,ys,zs=[g[k] for k in ('x_planes_mm','y_planes_mm','z_planes_mm')]
    need(all(all(a<b for a,b in zip(v,v[1:])) for v in (xs,ys,zs)) and len(zs)==2,'invalid plane order')
    need([xs[0],ys[0],zs[0],xs[-1],ys[-1],zs[-1]]==p['cover_bounds_mm'],'cover endpoints mismatch')
    expected={f'X{i:02}Y{j:02}':[xs[i],ys[j],zs[0],xs[i+1],ys[j+1],zs[-1]] for i,j in itertools.product(range(len(xs)-1),range(len(ys)-1))}
    need(len(p['cells'])==len(expected) and {c['id']:c['bounds_mm'] for c in p['cells']}==expected,'partition missing/duplicate/changed bounds')
    for b in p['observed_native_bounds'].values():
        need(all(p['cover_bounds_mm'][i]<b[i] and p['cover_bounds_mm'][i+3]>b[i+3] for i in range(3)),'observed native bounds not fully enclosed')
    v=sum(math.prod(c['bounds_mm'][i+3]-c['bounds_mm'][i] for i in range(3)) for c in p['cells'])
    vol=math.prod(p['cover_bounds_mm'][i+3]-p['cover_bounds_mm'][i] for i in range(3))
    need(abs(v-vol)<1e-8,'partition cover volume mismatch')
    return dict(cell_count=len(expected),cover_volume_mm3=vol,sum_cell_box_volume_mm3=v,disjoint_interiors=True,exact_shared_planes=True)
def resource_limit():
    resource.setrlimit(resource.RLIMIT_AS,(3*1024**3,3*1024**3))
    resource.setrlimit(resource.RLIMIT_CPU,(75,80))
def bounded_run(args):
    o=args.out.resolve();o.mkdir(parents=True,exist_ok=True)
    p=read(args.plan);check_cover(p);report,m=load_inputs(args.pair,args.prep);need(plan(report,m)==p,'plan differs from actual archive-derived source layout/bounds')
    need(args.cell in [x['id'] for x in p['cells']],'unknown cell')
    result=o/(args.cell+'.json');need(not result.exists(),'result already exists; preserve immutable checkpoint')
    env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1')
    cmd=[sys.executable,'-B',str(P(__file__).resolve()),'worker','--pair',str(args.pair.resolve()),'--prep',str(args.prep.resolve()),'--plan',str(args.plan.resolve()),'--cell',args.cell,'--out',str(o)]
    try:
        s=subprocess.run(cmd,env=env,preexec_fn=resource_limit,timeout=90,capture_output=True,text=True)
        if not result.exists():write(result,dict(cell=args.cell,status='blocked',returncode=s.returncode,scope='bounded partition attempt failed before exact result; no equality claim'))
        # Do not publish local path-bearing exception text; preserve short status and external log hash.
        (o/(args.cell+'.process.log')).write_text(s.stdout+s.stderr)
        print(result.read_text())
        return 0 if s.returncode==0 and read(result).get('status')=='partition_pass' else 1
    except subprocess.TimeoutExpired as e:
        write(result,dict(cell=args.cell,status='blocked_timeout',scope='90-second bounded partition attempt expired; no equality claim'))
        return 1
def worker(args):
    import cadquery as cq
    from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut,BRepAlgoAPI_Common
    from OCP.Bnd import Bnd_Box
    from OCP.BRepBndLib import BRepBndLib
    def bounds(s):
        b=Bnd_Box();BRepBndLib.AddOptimal_s(s.wrapped,b,False,False);return list(b.Get())
    def op(a,b,algo):return a._bool_op((a,),(b,),algo,parallel=False)
    def qrow(q):
        solids=q.Solids();faces=len(q.Faces());edges=len(q.Edges());verts=len(q.Vertices())
        return dict(valid=q.isValid() and all(s.isValid() for s in solids),solids=len(solids),faces=faces,edges=edges,vertices=verts,adaptive_volume_mm3=sum(s.Volume(1e-8) for s in solids))
    def empty(r):return r['valid'] and all(r[k]==0 for k in ('solids','faces','edges','vertices','adaptive_volume_mm3'))
    report,m=load_inputs(args.pair,args.prep);p=read(args.plan);need(plan(report,m)==p,'plan archive mismatch')
    c=next(c for c in p['cells'] if c['id']==args.cell);o=args.out.resolve()
    files=o/'input';files.mkdir(exist_ok=True)
    with zipfile.ZipFile(args.pair) as z:
        for n,h in report['files'].items():
            f=files/n;f.write_bytes(z.read(n));need(sha(f)==h,'input native hash mismatch')
    pre=cq.Shape.importBrep(str(files/'six-before-export.brep'))
    post=cq.importers.importStep(str(files/'six-delivered.step')).val()
    for label,s0 in [('before',pre),('after',post)]:
        need(s0.isValid() and len(s0.Solids())==1,'actual input invalid')
        b=bounds(s0);expected=p['observed_native_bounds'][label];need(max(abs(a-b)for a,b in zip(b,expected))<.0001,'actual input bounds changed')
        need(all(p['cover_bounds_mm'][i]<b[i] and p['cover_bounds_mm'][i+3]>b[i+3] for i in range(3)),'actual loaded input outside full cover')
    b=c['bounds_mm'];box=cq.Solid.makeBox(*[b[i+3]-b[i] for i in range(3)],cq.Vector(*b[:3]))
    qa=op(pre,box,BRepAlgoAPI_Common());ra=qrow(qa);print('pre cell clip',ra,flush=True)
    qb=op(post,box,BRepAlgoAPI_Common());rb=qrow(qb);print('post cell clip',rb,flush=True)
    for q,r in [(qa,ra),(qb,rb)]:
        need(r['valid'] and (r['solids']>0 or empty(r)),'invalid/non-solid tangent clip retained: unresolved')
        if r['solids']>0:
            bb=bounds(q);need(all(bb[i]>=b[i]-.0001 and bb[i+3]<=b[i+3]+.0001 for i in range(3)),'clipped shape extends outside actual cell bounds')
    if empty(ra) and empty(rb):d1=ra;d2=rb
    else:
        need(ra['solids']>0 and rb['solids']>0,'one native cell empty while other has material')
        d1=qrow(op(qa,qb,BRepAlgoAPI_Cut()));print('pre minus post',d1,flush=True)
        d2=qrow(op(qb,qa,BRepAlgoAPI_Cut()));print('post minus pre',d2,flush=True)
    ok=empty(d1) and empty(d2)
    r=dict(cell=args.cell,bounds_mm=b,plan_sha256=sha(args.plan),source_pair_sha256=PAIR_SHA,status='partition_pass' if ok else 'partition_fail',clip_before=ra,clip_after=rb,missing_material=d1,added_material=d2,scope='one exact native spatial cell only; no whole-body equivalence or old gate override')
    write(o/(args.cell+'.json'),r)
    return 0 if ok else 1
def aggregate(p,root):
    cover=check_cover(p);expected={c['id']:c for c in p['cells']};results={}
    for c in expected:
        f=root/(c+'.json')
        if f.exists():results[c]=read(f)
    # Exact per-cell proof hashes, no accepted evidence from other plans.
    def zero_result(v):
        return isinstance(v,dict) and v.get('valid') is True and all(v.get(k)==0 for k in ('solids','faces','edges','vertices','adaptive_volume_mm3'))
    def sane_clip(v):
        return isinstance(v,dict) and v.get('valid') is True and isinstance(v.get('solids'),int) and v['solids']>=0 and isinstance(v.get('adaptive_volume_mm3'),(int,float)) and math.isfinite(v['adaptive_volume_mm3']) and v['adaptive_volume_mm3']>=0 and (v['solids']>0 or zero_result(v))
    good={c:r for c,r in results.items() if r.get('status')=='partition_pass' and r.get('cell')==c and r.get('bounds_mm')==expected[c]['bounds_mm'] and r.get('source_pair_sha256')==PAIR_SHA and zero_result(r.get('missing_material')) and zero_result(r.get('added_material')) and sane_clip(r.get('clip_before')) and sane_clip(r.get('clip_after'))}
    complete=len(good)==len(expected)
    sums={k:sum(r['clip_'+k]['adaptive_volume_mm3'] for r in good.values()) for k in ('before','after')}
    delta={k:sums[k]-p['original_volumes'][k]['adaptive_1e-8'] for k in sums} if complete else None
    conservation=complete and all(abs(v)<=.001 for v in delta.values())
    return dict(scope='partition result coverage only; original failed STEP gate unchanged, independent source guard/raw proof also required',cover=cover,passed_cells=len(good),expected_cells=len(expected),missing_or_failed=sorted(set(expected)-set(good)),adaptive_clip_sum_mm3=sums,full_cover_mass_delta_mm3=delta,full_cover_native_partition_and_conservation_pass=bool(conservation),whole_material_accepted=False)
def main():
    a=argparse.ArgumentParser();sub=a.add_subparsers(dest='command',required=True)
    for cmd in ('plan','run','worker'):
        b=sub.add_parser(cmd);b.add_argument('--pair',type=P,required=True);b.add_argument('--prep',type=P,required=True);b.add_argument('--out',type=P,required=True)
        if cmd!='plan':b.add_argument('--plan',type=P,required=True);b.add_argument('--cell',required=True)
    b=sub.add_parser('report');b.add_argument('--plan',type=P,required=True);b.add_argument('--results',type=P,required=True);b.add_argument('--out',type=P,required=True)
    x=a.parse_args()
    if x.command=='plan':
        r,m=load_inputs(x.pair,x.prep);p=plan(r,m);write(x.out,p);print(check_cover(p),p['first_bounded_control_cell']);return 0
    if x.command=='run':return bounded_run(x)
    if x.command=='worker':return worker(x)
    p=read(x.plan);q=aggregate(p,x.results)
    # Bind exact external plan hash to every result before any aggregate mark.
    if any(read(f).get('status')=='partition_pass' and read(f).get('plan_sha256')!=sha(x.plan) for f in x.results.glob('X*Y*.json')):
        q['full_cover_native_partition_and_conservation_pass']=False;q['plan_hash_mismatch']=True
    write(x.out,q);print(q);return 0
if __name__=='__main__':sys.exit(main())
