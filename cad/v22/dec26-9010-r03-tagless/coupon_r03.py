"""Prospective source-native R03 diagnostic. No CLI/native export or reservation.

Only call after separately approved source commit and exact R03 registry reservation.
Persist before/after every actual operation. Never retry or perform global cleanup.
"""
from pathlib import Path
import hashlib,importlib.util,json,math,os,subprocess,sys
from glyph_plan import plan
from compact_policy import check_identity,read_config,need,canonical_sha
from nd_ops import NDNative

V='cad/v22/'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def module(path,name):
    s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);sys.modules[name]=m;s.loader.exec_module(m);return m
def exact_source(repo,ref,pins):
    repo=Path(repo).resolve()
    git=lambda *a:subprocess.check_output(['/usr/bin/git','-C',str(repo),*a],text=True).strip()
    need(git('rev-parse','HEAD')==ref and not git('status','--porcelain=v1','--untracked-files=all','--ignored=matching'),'source checkout not exact/pristine')
    against=dict(pins)
    for rel in ('coupon_r03.py','glyph_plan.py','compact_policy.py','nd_ops.py','parameters.json'):
        path=Path(__file__).with_name(rel);q=path.relative_to(repo).as_posix();actual=sha(path)
        if q in against:need(against[q]==actual,'explicit pinned local module differs: '+q)
        against[q]=actual
    for rel,h in against.items():
        path=repo/rel
        need(path.is_file()and not path.is_symlink()and path.resolve().is_relative_to(repo),'unsafe source')
        need(sha(path)==h,'source bytes changed '+rel)
        need(hashlib.sha1(b'blob '+str(path.stat().st_size).encode()+b'\0'+path.read_bytes()).hexdigest()==git('rev-parse',ref+':'+rel),'source Git object differs '+rel)
    return against
class Journal:
    def __init__(self,path):
        self.f=Path(path).open('x');self.seq=0
    def add(self,kind,**fields):
        self.f.write(json.dumps({'seq':self.seq,'kind':kind,**fields},sort_keys=True,allow_nan=False)+'\n')
        self.f.flush();os.fsync(self.f.fileno());self.seq+=1
    def close(self):self.f.close()
class Engine:
    def __init__(self,native,journal):
        self.M=native;self.N=NDNative(native);self.J=journal
    def op(self,kind,a,b,label,single=False):
        self.J.add('operation-start',operation=kind,label=label)
        prev=len(self.N.reports)
        try:
            q=self.N.op(kind,a,b,label)
            ss,cc=self.M.classify(q,single=single,allow_contact=kind=='common')
            vol=sum(x.Volume(1e-8)for x in ss)
            need(math.isfinite(vol) and vol>=0,'invalid measured material')
            self.J.add('operation-end',label=label,status='pass',native_report=self.N.reports[prev:],solid_count=len(ss),contact_types=cc,valid_result=True,volume_mm3=vol)
            return q
        except Exception as e:
            self.J.add('operation-end',label=label,status='fail',native_report=self.N.reports[prev:],error=f'{type(e).__name__}: {e}')
            raise
    def cut(self,a,b,label,single=False):return self.op('cut',a,b,label,single)
    def common(self,a,b,label):return self.op('common',a,b,label)
    def fuse(self,a,b,label):return self.op('fuse',a,b,label,True)
def total(q):return sum(s.Volume(1e-8)for s in q.Solids())
def require_below(value,limit,label,J):
    J.add('metric',label=label,value=value,strict_limit=limit)
    need(math.isfinite(value)and 0<=value<limit,label+' failed')
def build_local_native(repo,ledger,expected_head,reviewed_commit,trace,*,return_native=False):
    """Return diagnostic only by default, no STEP/STL/PNG or registry write.

    A separate reviewed producer may explicitly retain the exact already
    validated in-memory solids via return_native=True, without regeneration.

    Must be launched via later reviewed mapped-kernel/runtime gate. Source
    checks precede all native imports; this function does not allocate.
    """
    cfg=read_config();repo=Path(repo).resolve();trace=Path(trace)
    need(not trace.exists() and not trace.is_symlink()and not trace.resolve().is_relative_to(repo) and not Path(ledger).resolve().is_relative_to(repo),'fresh external journal and ledger required')
    need(sys.flags.isolated and sys.flags.dont_write_bytecode and not sys.flags.optimize,'require isolated nonoptimized launcher')
    pins=exact_source(repo,reviewed_commit,cfg['source_pins'])
    R=module(repo/(V+'dec26-permanent-part-registry/registry.py'),'r03_registry')
    rows,state=R.check_chain_file(ledger,R.Source(repo,repo),expected_head)
    need(len(rows)>=170 and rows[168]['event_sha256']==cfg['parent_reservation_head'],'immutable failed R02 reservation missing')
    need(state['current_reservations']['TMK-9010']==cfg['identity'],'exact current R03 reservation required')
    d=state['revisions'][cfg['identity']]
    need(d['source']['commit']==reviewed_commit,'reservation/source mismatch')
    R.Source(repo,repo,reviewed_commit).attest(d['source'],feature=True)
    meaning=check_identity(cfg,d);design_sha=R.digest(d)
    input_ledger=sha(ledger);J=Journal(trace)
    J.add('start',identity=cfg['identity'],printed_text=cfg['printed_text'],scope='local-native-diagnostic-no-export',design_sha256=design_sha,ledger_head=expected_head,source_commit=reviewed_commit,source_pins=pins,meaning=meaning)
    try:
        import cadquery as cq
        M=module(repo/(V+'dec26-material-conservation-v2/source/material_v2.py'),'r03_material')
        helper=module(repo/(V+'dec26-native-part-labels/part_label.py'),'r03_label_projection')
        E=Engine(M,J);v=cq.Vector;tol=cfg['native_material_tolerance_mm3'];spec=cfg['label'];depth=spec['depth_mm'];over=spec['overshoot_mm']
        box=lambda o,s:cq.Solid.makeBox(*s,v(*o))
        def dim(q):
            b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
        def metric(value,label,limit=tol):return require_below(value,limit,label,J)
        def complete(a,b,label):
            metric(total(E.cut(a,b,label+'-a-minus-b')),label+'-a-minus-b');metric(total(E.cut(b,a,label+'-b-minus-a')),label+'-b-minus-a')
        def engraving(body,tools,label):
            initial=body;expected=[]
            for i,tool in enumerate(tools):
                k=f'{label}-glyph-{i:02d}';inside=E.common(body,tool,k+'-contact')
                # Exact full-depth contact for each disjoint constant-thickness tool.
                ideal=total(tool)*depth/(depth+over)
                J.add('metric',label=k+'-contact',actual_mm3=total(inside),ideal_mm3=ideal)
                metric(abs(total(inside)-ideal),k+'-contact-residual')
                h=E.cut(body,tool,k+'-engrave',True)
                removed=E.cut(body,h,k+'-removed');added=E.cut(h,body,k+'-added')
                metric(total(added),k+'-added')
                complete(removed,inside,k+'-intended-change')
                expected.append(inside);body=h
            expected=cq.Compound.makeCompound(expected)
            removed=E.cut(initial,body,label+'-all-removed')
            metric(total(E.cut(body,initial,label+'-all-added')),label+'-all-added')
            complete(removed,expected,label+'-all-intended-change')
            return body,removed
        tools=[]
        for i,(ch,polys) in enumerate(plan()):
            solids=[]
            for poly in polys:
                vv=[v(x,y,-depth)for x,y in poly]
                w=cq.Wire.makePolygon(vv+[vv[0]])
                solids.append(cq.Solid.extrudeLinear(cq.Face.makeFromWires(w),v(0,0,depth+over)))
            q=solids[0]
            for j,b in enumerate(solids[1:]):q=E.fuse(q,b,f'glyph-{i}-stroke-{j}')
            M.classify(q,single=True)
            screen=helper.projected_screen(q,[spec['nozzle_mm'],.8],strict=False)
            J.add('glyph-screen',index=i,char=ch,geometry_bbox_mm=dim(q),actual_screen=screen)
            need(screen['passed']is True and len(screen['components'])==1,'actual glyph .4/.8 screen rejected')
            tools.append(q)
        for i,a in enumerate(tools):
            for j,b in enumerate(tools[:i]):
                # Conservative bbox disjoint validation, no fake intersection.
                x=a.BoundingBox();y=b.BoundingBox();gap=x.xmin-y.xmax
                J.add('glyph-gap',indices=[j,i],actual_bbox_gap_mm=gap)
                need(gap>=.8-1e-6,'actual glyph gap below target')
        # Native simple local witness first; not a print/export.
        local=box((-16,-4,-1.8),(32,8,1.8))
        _,_=engraving(local,tools,'isolated-flat-witness')
        J.add('phase-pass',phase='isolated-flat-witness')
        source=repo/(V+'dec25-swarm/case-full-42/lower-v9a')
        sys.path.insert(0,str(source))
        from assemble_negative_v9 import build as negative
        n=negative(marker_diameter=cfg['marker']['diameter_mm'])
        for name in ('assemble_negative_v9','serial_ops','pin_tools','rail_web_v9','seat_upper','socket_base','socket_junctions_v5','socket_profile','wire_exit'):
            need(Path(sys.modules[name].__file__).resolve()==source/(name+'.py'),'unexpected V9a source import')
        M.classify(n,single=True)
        stock=box(cfg['stock']['origin'],cfg['stock']['size']);before=E.cut(stock,n,'current-v9a-coupon',True)
        m=cfg['marker'];marker=cq.Solid.makeCylinder(m['diameter_mm']/2,m['height_mm'],v(*m['origin']))
        marker_before=total(E.common(before,marker,'source-marker-before'))
        expected_marker=math.pi*(m['diameter_mm']/2)**2*m['height_mm']
        metric(abs(marker_before-expected_marker),'marker-before',1e-10)
        safe=box(cfg['safe_side']['origin'],cfg['safe_side']['size'])
        # Entire actual cutter protected, including every void, rail and pin.
        metric(total(E.common(safe,n,'side-zone-v9a-clearance')),'side-zone-v9a-clearance')
        margin=safe.distance(n)
        J.add('metric',label='actual-native-min-side-zone-to-complete-v9a-cutter',value_mm=margin,required_min_mm=cfg['safe_side']['min_residual_wall_mm'])
        need(math.isfinite(margin)and margin>=cfg['safe_side']['min_residual_wall_mm'],'side residual stock margin below target')
        # Land in true native plane and full depth, oriented upright in print Z.
        plane=cq.Plane(origin=tuple(spec['origin']),xDir=tuple(spec['x_dir']),normal=tuple(spec['normal']))
        posed=[q.transformShape(plane.rG)for q in tools]
        footprint=cq.Compound.makeCompound(posed).BoundingBox()
        land=spec['edge_land_mm']
        land_inside=box((-13,footprint.ymin-land,footprint.zmin-land),(depth,footprint.ylen+2*land,footprint.zlen+2*land))
        face_candidates=[f for f in before.Faces() if f.geomType()=='PLANE'and f.normalAt().x<-.999 and abs(f.Center().x+13)<1e-7 and f.distance(cq.Vertex.makeVertex(*spec['origin']))<1e-7]
        need(len(face_candidates)==1,'actual unambiguous exterior side face required')
        metric(abs(total(E.common(before,land_inside,'actual-depth-edge-land'))-total(land_inside)),'actual-depth-edge-land-residual')
        for i,q in enumerate(posed):
            metric(total(E.cut(q,safe,f'posed-glyph-{i}-outside-safe')),f'posed-glyph-{i}-outside-safe')
        protected=E.cut(stock,safe,'stock-outside-exact-mark-zone')
        J.add('phase-pass',phase='source-native-pre-cut',marker_before_mm3=marker_before,expected_marker_mm3=expected_marker,actual_side_clearance_mm=margin,land_world_bounds=dim(land_inside),face_normal=list(face_candidates[0].normalAt().toTuple()),print_transform=spec['print_transform'])
        after,removed=engraving(before,posed,'actual-coupon')
        metric(total(E.cut(removed,safe,'actual-removed-outside-safe')),'actual-removed-outside-safe')
        complete(E.common(before,protected,'protected-material-before'),E.common(after,protected,'protected-material-after'),'all-stock-outside-mark-zone')
        marker_after=total(E.common(after,marker,'source-marker-after'))
        metric(abs(marker_after-marker_before),'marker-after',1e-10)
        # Exact thin solid sections through the actual side engraving at 3 depths.
        expected=cq.Compound.makeCompound([E.common(before,q,f'section-tool-{i}')for i,q in enumerate(posed)])
        th=cfg['section_thickness_mm']
        for z in cfg['section_depths_mm']:
            slab=box((-13+z-th/2,footprint.ymin-.1,footprint.zmin-.1),(th,footprint.ylen+.2,footprint.zlen+.2))
            complete(E.common(removed,slab,f'actual-section-{z}'),E.common(expected,slab,f'expected-section-{z}'),f'section-{z}')
        # Print-oriented lateral recess depth is bounded geometrically, not
        # physical/slicer support verification; subsequent actual screen required.
        penetration=removed.BoundingBox().xmax+13
        metric(abs(penetration-depth),'actual-lateral-engraving-depth')
        M.classify(after,single=True)
        need(sha(ledger)==input_ledger and exact_source(repo,reviewed_commit,cfg['source_pins'])==pins,'trusted inputs changed')
        receipt={'identity':cfg['identity'],'scope':'local-native-diagnostic-no-export','design_sha256':design_sha,'printed_text':cfg['printed_text'],'status':'local_native_pass','glyph_count':len(tools),'postlabel_material_verified':True,'side_wall_verified':True,'native_report_verified':True,'section_verified':True,'actual_lateral_depth_mm':penetration,'print_transform_identity_verified':spec['print_transform']==[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]],'actual_side_support_screen_pass':False,'printability':'side engraving physical and slicer support unverified; requires subsequent independent screen','physical_release':False,'exported':False}
        J.add('finish',**receipt)
        return (receipt,before,after,removed) if return_native is True else receipt
    except Exception as e:
        J.add('failure',error=f'{type(e).__name__}: {e}',release=False,exported=False);raise
    finally:J.close()
