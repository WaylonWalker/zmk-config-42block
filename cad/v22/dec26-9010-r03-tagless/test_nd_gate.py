"""Mock state-machine tests only; no native binding imported or called."""
import unittest,sys
from nd_ops import report_checked
class Gravity:
    Message_Warning='warn';Message_Alarm='alarm';Message_Fail='fail'
class Alerts:
    def __init__(self,n):self.n=n
    def Extent(self):return self.n
class Mock:
    def __init__(self,mode='ok'):
        self.mode=mode;self.nd=False;self.performed=False;self.calls=[];self.count=0
    def SetNonDestructive(self,x):
        self.calls.append(('set',x));self.nd=x if self.mode!='bad-before'else False
    def NonDestructive(self):
        self.calls.append(('get',self.performed));return self.nd
    def FuzzyValue(self):return 1e-7 if self.mode!='fuzzy' or not self.performed else 2e-7
    def Perform(self):
        self.calls.append(('perform',self.nd))
        if self.mode=='throw':raise RuntimeError('mock native failure')
        self.performed=True
        if self.mode=='bad-after':self.nd=False
    def IsDone(self):return self.mode!='isdone'
    def HasErrors(self):return self.mode=='err'
    def HasWarnings(self):return self.mode=='warning'
    def GetReport(self):return None if self.mode=='no-report' else self
    def GetAlerts(self,l):return Alerts(1 if self.mode=='alert' and l=='alarm'else 0)
    def Shape(self):
        self.calls.append(('shape',self.performed));return self
    def IsNull(self):return self.mode=='null'
def validate(row):
    if not(row['completed'] and not row['has_errors'] and not row['has_warnings'] and all(row[x]==0 for x in ('alarms','warning_count','failures'))):
        raise ValueError('reported error')
class Tests(unittest.TestCase):
    def test_success_explicit_set_and_get(self):
        q=Mock();row={}
        self.assertIs(report_checked(q,Gravity,validate,row),q)
        self.assertEqual(q.calls,[('set',True),('get',False),('perform',True),('get',True),('shape',True)])
        self.assertIs(row['non_destructive_before'],True);self.assertIs(row['non_destructive_after'],True)
        self.assertEqual(row['native_default_fuzzy'],row['native_final_fuzzy'])
    def test_reject_all_invalid_states(self):
        for mode in ['bad-before','bad-after','fuzzy','isdone','err','warning','alert','no-report','null','throw']:
            q=Mock(mode);row={}
            with self.subTest(mode=mode):
                with self.assertRaises((ValueError,RuntimeError)):report_checked(q,Gravity,validate,row)
                if mode=='bad-before':self.assertFalse(q.performed)
                if mode!='null':self.assertFalse(any(c[0]=='shape'for c in q.calls))
    def test_missing_getter_fail_closed(self):
        q=Mock();q.NonDestructive=None
        with self.assertRaises(ValueError):report_checked(q,Gravity,validate,{})
        self.assertFalse(q.performed)
    def test_no_native_import(self):
        self.assertNotIn('cadquery',sys.modules);self.assertNotIn('OCP',sys.modules)
if __name__=='__main__':unittest.main()
