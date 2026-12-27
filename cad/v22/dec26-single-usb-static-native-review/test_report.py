import unittest,sys
from report_preflight import report_gate
class Gravity:Message_Warning='warning';Message_Alarm='alarm';Message_Fail='fail'
class Alerts:
 def __init__(self,n):self.n=n
 def Extent(self):return self.n
class Report:
 def __init__(self,d):self.d=d
 def GetAlerts(self,g):return Alerts(self.d.get(g,0))
class Shape:
 def __init__(self,null=False):self.null=null
 def IsNull(self):return self.null
class Algo:
 def __init__(self,**kw):self.kw=kw;self.done=False
 def FuzzyValue(self):return 0.002 if self.done and self.kw.get('fuzzy')else 1e-7
 def Perform(self):
  if self.kw.get('exception'):raise RuntimeError('perform failed')
  self.done=True
 def HasErrors(self):return self.kw.get('error',False)
 def HasWarnings(self):return self.kw.get('warning',False)
 def GetReport(self):return None if self.kw.get('missingreport')else Report(self.kw.get('alerts',{}))
 def Shape(self):return Shape(self.kw.get('null',False))
class AlgoDone(Algo):
 def IsDone(self):return self.kw.get('isdone',True)
class Tests(unittest.TestCase):
 def test_nominal(self):
  for impl in (Algo,AlgoDone):
   rows=[];s,r=report_gate(impl(),Gravity,rows,'clip')
   self.assertEqual(r['completed'],True);self.assertEqual(r['native_final_fuzzy'],1e-7);self.assertFalse(s.IsNull())
 def test_reject(self):
  cases=[Algo(error=True),Algo(warning=True),Algo(error='false'),Algo(alerts={'warning':1}),Algo(alerts={'alarm':1}),Algo(alerts={'fail':1}),Algo(alerts={'fail':-1}),Algo(fuzzy=True),Algo(null=True),Algo(exception=True),Algo(missingreport=True),AlgoDone(isdone=False)]
  for x in cases:
   with self.subTest(c=x.kw):
    rows=[]
    with self.assertRaises((ValueError,RuntimeError)):report_gate(x,Gravity,rows,'clip')
    self.assertEqual(rows[0]['status'],'failed_closed');self.assertIn('error',rows[0])
 def test_no_kernel_import(self):
  self.assertNotIn('cadquery',sys.modules);self.assertNotIn('OCP.BOPAlgo',sys.modules)
if __name__=='__main__':unittest.main(verbosity=2)
