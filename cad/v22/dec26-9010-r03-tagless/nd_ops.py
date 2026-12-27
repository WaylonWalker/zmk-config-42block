"""Dedicated prospective non-destructive R03 BOP service.

Reuses exact reviewed material_v2 material classification, measurement and
report validation; changes only operation setup and auditable ND checks.
No import of CAD at metadata/test module load; no global patch or fallback.
"""
from math import isfinite

def need(ok,msg):
    if not ok:raise ValueError(msg)

def report_checked(algo,gravity,validate,row):
    """Perform one native operation with verified non-destructive mode."""
    row.update(completed=False,status_api='BOPAlgo_BOP.Perform + NonDestructive + HasErrors/HasWarnings/GetReport; IsDone if exposed',parallel=False)
    need(callable(getattr(algo,'SetNonDestructive',None))and callable(getattr(algo,'NonDestructive',None)),'native ND setter/getter unavailable')
    algo.SetNonDestructive(True)
    row['non_destructive_before']=algo.NonDestructive()
    need(row['non_destructive_before']is True,'native ND not enabled before Perform')
    row['native_default_fuzzy']=algo.FuzzyValue()
    need(type(row['native_default_fuzzy']) in (int,float) and isfinite(row['native_default_fuzzy'])and row['native_default_fuzzy']>=0,'invalid native fuzzy value')
    algo.Perform()
    row['completed']=True
    row['non_destructive_after']=algo.NonDestructive()
    row['native_final_fuzzy']=algo.FuzzyValue()
    need(row['non_destructive_after']is True,'native ND changed during Perform')
    need(type(row['native_final_fuzzy']) in (int,float) and isfinite(row['native_final_fuzzy'])and row['native_final_fuzzy']==row['native_default_fuzzy'],'native fuzzy changed/nonfinite')
    row['is_done']=algo.IsDone()if callable(getattr(algo,'IsDone',None))else None
    if callable(getattr(algo,'IsDone',None)):need(row['is_done']is True,'native IsDone false')
    row['has_errors']=algo.HasErrors();row['has_warnings']=algo.HasWarnings()
    need(type(row['has_errors'])is bool and type(row['has_warnings'])is bool,'native report status type')
    report=algo.GetReport()
    need(report is not None,'native report missing')
    for key,level in [('warning_count',gravity.Message_Warning),('alarms',gravity.Message_Alarm),('failures',gravity.Message_Fail)]:
        value=report.GetAlerts(level).Extent()
        need(type(value)is int and value>=0,'invalid native report count')
        row[key]=value
    validate(row)
    native=algo.Shape()
    row['null_result']=native.IsNull()
    need(row['null_result']is False,'native Boolean null result')
    return native

class NDNative:
    def __init__(self,material):
        self.M=material;self.reports=[]
    def op(self,kind,a,b,label):
        M=self.M
        aa,ac=M.classify(a,allow_contact=True);bb,bc=M.classify(b,allow_contact=True)
        if not aa or not bb:
            # Empty material algebra, no actual BOP. Preserve contact counts.
            if kind=='common' or (kind=='cut' and not aa):q=M.empty()
            elif kind=='cut':q=a
            else:q=a if aa else b
            info={'label':label,'operation':kind,'status':'explicit empty-material algebra','native_operation_performed':False,'input_contact_counts':[len(ac),len(bc)],'result_solids':len(M.classify(q,allow_contact=True)[0])}
            self.reports.append(info);return q
        need(not ac and not bc,'mixed material/contact input')
        import cadquery as cq
        from OCP.BOPAlgo import BOPAlgo_BOP,BOPAlgo_Operation
        from OCP.TopTools import TopTools_ListOfShape
        from OCP.Message import Message_Gravity
        row={'label':label,'operation':kind,'native_operation_performed':True,'status':'failed_closed'}
        self.reports.append(row)
        try:
            args,tools=TopTools_ListOfShape(),TopTools_ListOfShape();args.Append(a.wrapped);tools.Append(b.wrapped)
            op=BOPAlgo_BOP();op.SetArguments(args);op.SetTools(tools)
            op.SetOperation({'cut':BOPAlgo_Operation.BOPAlgo_CUT,'common':BOPAlgo_Operation.BOPAlgo_COMMON,'fuse':BOPAlgo_Operation.BOPAlgo_FUSE}[kind]);op.SetRunParallel(False)
            result=report_checked(op,Message_Gravity,M.validate_report,row)
            q=cq.Shape.cast(result);ss,cc=M.classify(q,allow_contact=(kind=='common'))
            if ss:M.measure(q,M.EPS[-1])
            row.update(result_solids=len(ss),result_contact_types=cc,result_classification='solid'if ss else('contact-only'if cc else'empty'),status='native_nd_pass',valid_result=True)
            return q
        except Exception as e:
            row['error']=f'{type(e).__name__}: {e}'
            raise
