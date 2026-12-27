"""Prospective material-conservation-v2. Diagnostic candidate ONLY.
Unchanged acceptance threshold 1e-5 mm3; original pilot residual 1e-6.
Uses direct report-aware OCCT Booleans; does not replace/edit source producer.
"""
from __future__ import annotations
import math, itertools, hashlib
from dataclasses import dataclass
import cadquery as cq
from OCP.BOPAlgo import BOPAlgo_BOP,BOPAlgo_Operation
from OCP.TopTools import TopTools_ListOfShape
from OCP.TopAbs import TopAbs_COMPOUND,TopAbs_COMPSOLID,TopAbs_SOLID,TopAbs_FACE,TopAbs_EDGE,TopAbs_VERTEX,TopAbs_SHELL
from OCP.TopoDS import TopoDS_Iterator
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRep import BRep_Tool
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.Message import Message_Gravity
VERSION='material-conservation-v2-prospective-1'
ABS_LIMIT=1e-5;RESIDUAL_LIMIT=1e-6;EPS=(1e-7,1e-9,1e-11)
class Reject(RuntimeError):pass
def must(ok,msg):
    if not ok:raise Reject(msg)
def finite(*v):return all(math.isfinite(x) for x in v)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def require_hash(p,h):must(digest(p)==h,'input SHA mismatch: '+p.name)
def children(s):
    it=TopoDS_Iterator(s)
    while it.More():
        yield it.Value();it.Next()
def leaf_shapes(s):
    # Compound/compsolid containers may contain actual solids or contact-only surfaces.
    if s.ShapeType() in (TopAbs_COMPOUND,TopAbs_COMPSOLID):
        for ch in children(s):yield from leaf_shapes(ch)
    else:yield s
def classify(q, *,single=False,allow_contact=False,trace=None,op_id=None,stage="classify"):
    """Return actual native closed solid leaves, explicitly classify empty/contact."""
    def evidence(event,**kw):
        if trace is not None:trace.emit(event,op_id,stage,**kw)
    present=q is not None and not q.wrapped.IsNull()
    evidence('classify-begin',non_null=present,single_required=single,allow_contact=allow_contact)
    must(present,'null shape')
    leaves=list(leaf_shapes(q.wrapped));solids=[];contacts=[]
    evidence('classify-topology',shape_type=str(q.wrapped.ShapeType()),leaf_types=[str(l.ShapeType())for l in leaves],leaf_count=len(leaves))
    if leaves:
        evidence('classify-before-aggregate-validity')
        av=BRepCheck_Analyzer(q.wrapped,True).IsValid()
        evidence('classify-aggregate-validity',valid=bool(av))
        must(av,'invalid native aggregate')
    for i,l in enumerate(leaves):
        kind=l.ShapeType()
        evidence('classify-before-leaf-validity',leaf_index=i,leaf_type=str(kind))
        lv=BRepCheck_Analyzer(l,True).IsValid()
        evidence('classify-leaf-validity',leaf_index=i,leaf_type=str(kind),valid=bool(lv))
        must(lv,'invalid native leaf')
        if kind==TopAbs_SOLID:
            s=cq.Shape.cast(l)
            evidence('classify-before-shell-enumeration',leaf_index=i)
            shells=s.Shells();closed=[]
            # Preserve original all(...) short-circuit behavior on first open shell.
            for j,x in enumerate(shells):
                evidence('classify-before-shell-closure',leaf_index=i,shell_index=j,shell_count=len(shells))
                closed.append(bool(BRep_Tool.IsClosed_s(x.wrapped)))
                if not closed[-1]:break
            evidence('classify-shell-closure',leaf_index=i,shell_count=len(shells),shell_closed_flags=closed,unexamined_shell_count=len(shells)-len(closed))
            must(bool(shells) and all(closed),'open or missing shell')
            solids.append(s)
        elif kind in (TopAbs_FACE,TopAbs_EDGE,TopAbs_VERTEX):
            contacts.append(str(kind))
        else:
            raise Reject('unsupported/open non-solid result: '+str(kind))
    evidence('classify-final-counts',solid_count=len(solids),contact_types=contacts)
    if single:must(len(solids)==1 and not contacts,'expected single coherent closed solid')
    if contacts:must(allow_contact and not solids,'unexpected/mixed lower-dimensional result')
    return solids,contacts
def validate_report(report):
    must(report['completed'] and not report['has_errors'] and not report['has_warnings'] and report['alarms']==0 and report['failures']==0 and report['warning_count']==0,'native Boolean error/warning/noncompletion')
def validate_mass(m,err,eps,positive):
    must(finite(m,err) and err>=0 and err<=10*eps,'invalid/nonfinite/unreasonable native integration estimate')
    must(m>0 if positive else m==0,'nonpositive orientation or unexpected empty mass')
def measure(q,eps,allow_contact=False,trace=None,op_id=None,stage="measure"):
    ss,cc=classify(q,allow_contact=allow_contact,trace=trace,op_id=op_id,stage=stage)
    values=[];errsum=0.;masssum=0.
    for s in ss:
        if trace is not None:trace.emit('measure-start',op_id,stage,eps=eps)
        prop=GProp_GProps();err=BRepGProp.VolumeProperties_s(s.wrapped,prop,eps,True,False);m=prop.Mass()
        if trace is not None:trace.emit('measure-before-mass-gate',op_id,stage,eps=eps,mass_mm3=m if math.isfinite(m) else str(m),relative_error=err if math.isfinite(err) else str(err))
        validate_mass(m,err,eps,True)
        values.append({'mass_mm3':m,'relative_error_estimate':err,'abs_error_estimate_mm3':abs(m)*err})
        masssum+=m;errsum+=abs(m)*err
    must(finite(masssum,errsum),'nonfinite sum')
    return {'mass_mm3':masssum,'abs_error_estimate_mm3':errsum,'solid_count':len(ss),'contact_types':cc,'components':values}
def require_empty(q,name,contact=False,trace=None,op_id=None):
    s,c=classify(q,allow_contact=contact,trace=trace,op_id=op_id,stage="require-empty:"+name)
    if trace is not None:trace.emit('require-empty-before-gate',op_id,'require-empty:'+name,solid_count=len(s),contact_types=c)
    must(not s,f'{name}: unexpected solid material')
    return {'solids':0,'contact_types':c,'classification':'contact-only' if c else 'empty'}
def empty():return cq.Compound.makeCompound([])
def solids(q):return bool(classify(q,allow_contact=True)[0])
class Native:
    def __init__(self,trace=None,context="native"):self.reports=[];self.trace=trace;self.context=context;self.last_op_id=None
    def op(self,kind,a,b,label):
        op_id=self.trace.begin(kind,label,self.context)if self.trace is not None else None
        self.last_op_id=op_id
        try:return self._op(kind,a,b,label,op_id)
        except Exception as e:
            if self.trace is not None:self.trace.exception(op_id,e)
            raise
    def _op(self,kind,a,b,label,op_id):
        def evidence(event,stage,**kw):
            if self.trace is not None:self.trace.emit(event,op_id,stage,**kw)
        # Explicit empty set algebra, with no fake native operation.
        aa,ac=classify(a,allow_contact=True,trace=self.trace,op_id=op_id,stage="input-a");bb,bc=classify(b,allow_contact=True,trace=self.trace,op_id=op_id,stage="input-b")
        if not aa or not bb:
            if kind=='common' or (kind=='cut' and not aa):q=empty()
            elif kind=='cut':q=a
            else:q=a if aa else b
            info={'label':label,'operation':kind,'status':'explicit empty-material algebra','input_contact_counts':[len(ac),len(bc)],'result':classify(q,allow_contact=True,trace=self.trace,op_id=op_id,stage='empty-algebra-output')[0].__len__()}
            self.reports.append(info);evidence("operation-success","empty-algebra-output",report=info);return q
        must(not ac and not bc,'mixed material/contact input')
        args,tools=TopTools_ListOfShape(),TopTools_ListOfShape();args.Append(a.wrapped);tools.Append(b.wrapped)
        algo=BOPAlgo_BOP();algo.SetArguments(args);algo.SetTools(tools);algo.SetOperation({'cut':BOPAlgo_Operation.BOPAlgo_CUT,'common':BOPAlgo_Operation.BOPAlgo_COMMON,'fuse':BOPAlgo_Operation.BOPAlgo_FUSE}[kind]);algo.SetRunParallel(False)
        initial_fuzzy=algo.FuzzyValue()
        evidence("native-perform-start","perform",native_default_fuzzy=initial_fuzzy)
        try:algo.Perform()
        except Exception as e:
            self.reports.append({'label':label,'operation':kind,'completed':False,'exception':str(e)});evidence("native-perform-exception","perform",exception_type=type(e).__name__,exception_message=str(e));raise Reject('native Boolean exception') from e
        rep=algo.GetReport()
        info={'label':label,'operation':kind,'completed':True,'status_api':'BOPAlgo_BOP.Perform + HasErrors/HasWarnings/GetReport + non-null Shape (binding has no IsDone)','has_errors':algo.HasErrors(),'has_warnings':algo.HasWarnings(),'warning_count':rep.GetAlerts(Message_Gravity.Message_Warning).Extent(),'alarms':rep.GetAlerts(Message_Gravity.Message_Alarm).Extent(),'failures':rep.GetAlerts(Message_Gravity.Message_Fail).Extent(),'native_default_fuzzy':initial_fuzzy,'native_final_fuzzy':algo.FuzzyValue(),'parallel':False}
        self.reports.append(info);evidence("native-report-before-gate","native-report",report=info);validate_report(info)
        must(info['native_default_fuzzy']==info['native_final_fuzzy'],'fuzzy tolerance changed')
        out=algo.Shape();evidence("native-result-before-cast","native-shape",non_null=not out.IsNull());must(not out.IsNull(),'native Boolean null result')
        q=cq.Shape.cast(out);ss,cc=classify(q,allow_contact=(kind=='common'),trace=self.trace,op_id=op_id,stage="result-classification")
        if ss:measure(q,EPS[-1],trace=self.trace,op_id=op_id,stage="result-mass-reclassification")
        info.update(result_solids=len(ss),result_contact_types=cc,result_classification='solid' if ss else ('contact-only' if cc else 'empty'))
        evidence('operation-success','complete',report=info)
        return q
    def cut(self,a,b,label):return self.op('cut',a,b,label)
    def common(self,a,b,label):return self.op('common',a,b,label)
    def fuse(self,a,b,label):return self.op('fuse',a,b,label)
@dataclass(frozen=True)
class Box:
    lo:tuple[float,float,float];hi:tuple[float,float,float]
    def __post_init__(self):
        must(len(self.lo)==len(self.hi)==3 and finite(*self.lo,*self.hi) and all(a<b for a,b in zip(self.lo,self.hi)),'invalid partition box')
    def volume(self):return math.prod(b-a for a,b in zip(self.lo,self.hi))
    def shape(self):return cq.Solid.makeBox(*(b-a for a,b in zip(self.lo,self.hi)),cq.Vector(*self.lo))
    def contains(self,o,strict=False):
        return all((a<c and d<b) if strict else (a<=c and d<=b) for a,b,c,d in zip(self.lo,self.hi,o.lo,o.hi))
    def common_volume(self,o):return math.prod(max(0,min(a,b)-max(c,d))for a,b,c,d in zip(self.hi,o.hi,self.lo,o.lo))
    def json(self):return {'lo':self.lo,'hi':self.hi}
def bounds(q):
    b=q.BoundingBox();return Box((b.xmin,b.ymin,b.zmin),(b.xmax,b.ymax,b.zmax))
def domain(before,after,margin=2):
    a,b=bounds(before),bounds(after);return Box(tuple(min(x,y)-margin for x,y in zip(a.lo,b.lo)),tuple(max(x,y)+margin for x,y in zip(a.hi,b.hi)))
def seven(D,K):
    must(D.contains(K,True),'crop must lie strictly inside enclosing domain')
    x,y,z=D.lo;X,Y,Z=D.hi;a,b,c=K.lo;A,B,C=K.hi
    return [('local',K),('x-low',Box((x,y,z),(a,Y,Z))),('x-high',Box((A,y,z),(X,Y,Z))),('y-low',Box((a,y,z),(A,b,Z))),('y-high',Box((a,B,z),(A,Y,Z))),('z-low',Box((a,b,z),(A,B,c))),('z-high',Box((a,b,C),(A,B,Z)))]
def check_partition(D,K,cells):
    must(len(cells)==7 and {n for n,_ in cells}=={'local','x-low','x-high','y-low','y-high','z-low','z-high'},'wrong cell inventory')
    must(dict(cells)['local']==K and all(D.contains(c)for _,c in cells),'wrong crop/domain coverage')
    must(all(a.common_volume(b)==0 for (_,a),(_,b) in itertools.combinations(cells,2)),'partition positive overlap')
    v=math.fsum(c.volume()for _,c in cells)
    # Arithmetic coverage precision, not a material acceptance tolerance.
    must(abs(v-D.volume())<=max(1e-10,abs(D.volume())*1e-14),'partition gap/coverage mismatch')
    return {'domain_mm3':D.volume(),'cell_sum_mm3':v,'pairwise_positive_volume_overlap':0}
def aggregate_deviations(v):
    must(all(finite(x) and x>=0 for x in v),'invalid deviation')
    total=math.fsum(v);must(total<ABS_LIMIT,'aggregate material deviation over same absolute limit');return total
def convergence(rows):
    must(tuple(x['eps']for x in rows)==EPS,'nonpredeclared precision sequence')
    for v in rows:
        must(finite(v['delta_mm3'],v['signed_delta_mm3'],v['abs_estimate_sum_mm3']) and v['delta_mm3']>=0 and v['abs_estimate_sum_mm3']>=0,'invalid convergence data')
    a,b=rows[-2:]
    must(a['delta_mm3']<ABS_LIMIT and b['delta_mm3']<ABS_LIMIT,'both tight global balance checks required')
    must(abs(a['signed_delta_mm3']-b['signed_delta_mm3'])<ABS_LIMIT,'unstable tight signed changes')
    must(b['delta_mm3']+b['abs_estimate_sum_mm3']<ABS_LIMIT,'tight estimated error plus delta exceeds same absolute limit')
def triplet(before,after,expected):
    rows=[]
    for eps in EPS:
        bm,am,em=[measure(q,eps,allow_contact=True)for q in (before,after,expected)]
        delta=(bm['mass_mm3']-am['mass_mm3'])-em['mass_mm3']
        rows.append({'eps':eps,'before':bm,'after':am,'expected':em,'signed_delta_mm3':delta,'delta_mm3':abs(delta),'abs_estimate_sum_mm3':sum(x['abs_error_estimate_mm3']for x in (bm,am,em))})
    return rows
def reconstruct(N,q,parts,name):
    z=empty()
    for i,p in enumerate(parts):z=N.fuse(z,p,f'{name}: union {i}')
    f=N.cut(q,z,name+': missing reconstructed');g=N.cut(z,q,name+': excess reconstructed')
    require_empty(f,name+' missing');require_empty(g,name+' added')
    # Clip mass sums and directed native equivalence; no per-cell acceptance budgets.
    rows=[]
    for eps in EPS:
        total=math.fsum(measure(v,eps,allow_contact=True)['mass_mm3']for v in parts)
        exact=measure(q,eps,allow_contact=True)['mass_mm3'];rows.append({'eps':eps,'cell_sum_mm3':total,'whole_mm3':exact,'delta_mm3':abs(total-exact)})
    must(all(x['delta_mm3']<ABS_LIMIT for x in rows[-2:]),name+' reconstruction numeric discrepancy')
    return rows
def verify(before,after,tool,target,K,D=None,analytic_expected=None,require_analytic=False,trace=None):
    """Native geometry evidence only. Caller must separately enforce source marker,
    actual raw/STEP roundtrip, station/hardware guards, and approved source identity.
    """
    N=Native(trace=trace,context='seven-cell-material');report={'version':VERSION,'threshold_mm3':ABS_LIMIT,'pilot_residual_threshold_mm3':RESIDUAL_LIMIT,'status':'INCOMPLETE','operations':N.reports}
    try:
        classify(before,single=True);classify(after,single=True);classify(tool,single=True);classify(target,single=True)
        for n,q in [('before',before),('after',after),('tool',tool),('target',target)]:measure(q,EPS[-1])
        D=D or domain(before,after)
        # K contains tool AND target with strict margin. Target may include only permitted source region.
        must(K.contains(bounds(tool),True) and K.contains(bounds(target),True),'source tool/target not strictly in crop')
        cells=seven(D,K);report['partition']=check_partition(D,K,cells)
        report['partition']['cells']=[{'name':n,**b.json()}for n,b in cells]
        for k,q in [('before',before),('after',after)]:require_empty(N.cut(q,D.shape(),k+' outside D'),k+' outside D')
        require_empty(N.cut(target,tool,'target outside tool'),'target outside tool')
        excluded=N.cut(tool,target,'tool outside target')
        require_empty(N.common(before,excluded,'unintended source tool segment material'),'unintended source segment',True)
        E=N.common(before,target,'expected actual source material')
        if require_analytic:must(analytic_expected is not None,'independent analytic expected required')
        if analytic_expected is not None:
            must(finite(analytic_expected) and analytic_expected>=0,'invalid analytic witness')
            require_empty(N.cut(target,before,'analytic target not fully contained'),'analytic target not fully contained')
            am=measure(E,EPS[-1],True);d=abs(am['mass_mm3']-analytic_expected)
            report['analytic']={'expected_mm3':analytic_expected,'native_mm3':am['mass_mm3'],'delta_mm3':d}
            must(d+am['abs_error_estimate_mm3']<ABS_LIMIT,'analytic material mismatch')
        report['legacy_default']={'before_mm3':before.Volume(),'after_mm3':after.Volume(),'expected_mm3':E.Volume() if solids(E) else 0.}
        l=report['legacy_default'];l['delta_mm3']=abs((l['before_mm3']-l['after_mm3'])-l['expected_mm3']);l['pass']=finite(l['delta_mm3']) and l['delta_mm3']<ABS_LIMIT
        global_res=N.common(after,target,'pilot residual');res=measure(global_res,EPS[-1],True);report['pilot_residual']=res
        must(res['mass_mm3']+res['abs_error_estimate_mm3']<RESIDUAL_LIMIT,'pilot residual exceeds unchanged gate')
        report['cells']=[];Bparts=[];Cparts=[];Eparts=[];deviations=[]
        for name,box in cells:
            shp=box.shape();B=N.common(before,shp,name+' before clip');C=N.common(after,shp,name+' after clip');Ecell=N.common(B,target,name+' expected')
            Bparts.append(B);Cparts.append(C);Eparts.append(Ecell)
            R=N.cut(B,C,name+' actual removed');A=N.cut(C,B,name+' actual added');X=N.cut(R,Ecell,name+' excess');M=N.cut(Ecell,R,name+' missing')
            info={'name':name,'sets':{n:[measure(q,eps,allow_contact=True)for eps in EPS]for n,q in [('before',B),('after',C),('expected',Ecell),('removed',R),('added',A),('excess',X),('missing',M)]}}
            report['cells'].append(info)
            # The aggregate scalar budget cannot hide any positive unintended signed solid.
            for n,q in [('added',A),('excess',X),('missing',M)]:
                ms=info['sets'][n][-1];deviations.append(ms['mass_mm3']+ms['abs_error_estimate_mm3'])
                require_empty(q,name+' '+n,True)
            if name!='local':
                require_empty(Ecell,name+' exterior expected',True);require_empty(R,name+' exterior removed',True)
            rows=triplet(B,C,Ecell);info['convergence']=rows;convergence(rows)
        report['aggregate_unintended_mm3']=aggregate_deviations(deviations)
        report['reconstruction']={'before':reconstruct(N,before,Bparts,'before'),'after':reconstruct(N,after,Cparts,'after'),'expected':reconstruct(N,E,Eparts,'expected')}
        report['global']=triplet(before,after,E);convergence(report['global'])
        report['status']='PROSPECTIVE MATERIAL DIAGNOSTIC PASS; NOT SOURCE OR PRODUCT RELEASE'
    except Exception as e:
        report['status']='FAIL CLOSED';report['failure']=f'{type(e).__name__}: {e}'
        if trace is not None:trace.emit('verification-failed-closed',N.last_op_id,'seven-cell-exception',exception_type=type(e).__name__,exception_message=str(e))
    return report
