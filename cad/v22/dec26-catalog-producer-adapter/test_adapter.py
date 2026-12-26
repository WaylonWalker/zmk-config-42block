import pathlib,tempfile,unittest
from producer_adapter import scrub_audit,local_path,source_check
P=pathlib.Path
class Adapter(unittest.TestCase):
    def test_sanitize_only_path(self):
        a={'raw':{'input':'/workspace/private/native/labeled-part.stl','sha256':'x'},'files_sha256':{'labeled-part.stl':'x'},'scope':'native evidence'}
        b=scrub_audit(a,P('labeled-part.stl'));self.assertEqual(b['raw']['input'],'labeled-part.stl')
        self.assertEqual(a['files_sha256'],b['files_sha256']);self.assertTrue(a['raw']['input'].startswith('/workspace/'))
    def test_reject_other_private_path(self):
        with self.assertRaises(ValueError):scrub_audit({'raw':{'input':'part.stl'},'other':'/home/user/source'},P('part.stl'))
    def test_reject_wrong_audit_name(self):
        with self.assertRaises(ValueError):scrub_audit({'raw':{'input':'other.stl'}},P('part.stl'))
    def test_reject_parent(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):local_path(P(d),'../other.stl','.stl')
    def test_reject_fabricated_source(self):
        with self.assertRaises(ValueError):source_check(P('.'),{'commit':'local-uncommitted','path':'cad/example.py'},'x')
if __name__=='__main__':unittest.main()
