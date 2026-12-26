"""Lightweight source validations; one native coupon export separately proven."""
import dataclasses,unittest
from pathlib import Path
import cadquery as cq
import part_label as m
F=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
def spec(**kw):
    return dataclasses.replace(m.LabelSpec('TMK-9090','R01',(0,0,4),(0,0,1),(1,0,0),m.IDENTITY,surface_description='fixture non-functional top'),**kw)
def guards():return {k:m.Guard(not_applicable_reason='synthetic test fixture has no this feature')for k in m.GUARD_NAMES}
class LabelTests(unittest.TestCase):
    def test_full(self):self.assertEqual(m.label_text(spec()),'TMK-9090 R01')
    def test_compact(self):self.assertEqual(m.label_text(spec(label_format='compact')),'9090 R01')
    def test_stacked(self):
        s=spec(label_format='stacked',revision_offset_y_mm=-7.)
        t,_=m.validate_spec(s);self.assertEqual([x[0]for x in m.lines_for(s,t)],['TMK-9090','R01'])
    def test_fit_line_no_inference(self):
        s=spec(label_format='stacked',revision_offset_y_mm=-7.,fit_profile='standard',clearance_value=.25,clearance_unit='mm',fit_dimension='CLR',print_calibration=True,calibration_with_revision=True,side_mark='C')
        t,_=m.validate_spec(s);self.assertEqual([x[0]for x in m.lines_for(s,t)],['TMK-9090 C','R01 CLR +0.25mm'])
    def test_nominal_format_and_sign(self):
        for profile,value,delta,label in [('tight',.15,-.10,'R01 -0.10 .15 C'),('standard',.25,0.,'R01 NOM .25 C'),('loose',.35,.10,'R01 +0.10 .35 C')]:
            s=spec(label_format='stacked',revision_offset_y_mm=-7.,fit_profile=profile,clearance_value=value,clearance_unit='mm',fit_dimension='CLR',print_calibration=True,calibration_with_revision=True,side_mark='C',side_mark_with_revision=True,nominal_reference=.25,signed_delta=delta,fit_display='nominal_offset')
            t,_=m.validate_spec(s);self.assertEqual([x[0]for x in m.lines_for(s,t)],['TMK-9090',label])
    def test_nominal_actual_mismatch(self):
        s=spec(fit_profile='standard',clearance_value=.26,clearance_unit='mm',fit_dimension='CLR',nominal_reference=.25,signed_delta=0.,fit_display='nominal_offset')
        with self.assertRaisesRegex(ValueError,'must equal'):m.validate_spec(s)
    def test_empty_guard_exact_differences(self):
        b=cq.Solid.makeBox(2,2,2);empty=b.intersect(cq.Solid.makeBox(1,1,1,cq.Vector(20,20,20)))
        self.assertEqual(m.directed_guard_difference(empty,empty),[0,0])
        self.assertAlmostEqual(m.directed_guard_difference(empty,b)[1],8)
        self.assertAlmostEqual(m.directed_guard_difference(b,empty)[0],8)
    def test_fit_missing(self):
        with self.assertRaisesRegex(ValueError,'actual fit metadata'):m.validate_spec(spec(print_calibration=True))
    def test_id_bad(self):
        with self.assertRaisesRegex(ValueError,'part number'):m.validate_spec(spec(part_number='unknown'))
    def test_rev_bad(self):
        with self.assertRaisesRegex(ValueError,'revision'):m.validate_spec(spec(revision='R00'))
    def test_guard_missing(self):
        g=guards();del g['wire']
        with self.assertRaisesRegex(ValueError,'guard witnesses'):m.validate_guards(g)
    def test_guard_no_rationale(self):
        g=guards();g['seat']=m.Guard()
        with self.assertRaisesRegex(ValueError,'not-applicable reason'):m.validate_guards(g)
    def test_guard_shape(self):
        g=guards();g['mate']=m.Guard(cq.Solid.makeBox(1,2,3))
        m.validate_guards(g)
    def test_print_pose_native_transform(self):
        b=cq.Solid.makeBox(2,3,4,cq.Vector(0,0,-4))
        transform=((0,-1,0,10),(1,0,0,0),(0,0,1,4),(0,0,0,1))
        q=m.print_shape(b,transform)
        self.assertTrue(q.isValid());self.assertAlmostEqual(q.BoundingBox().zmin,0);self.assertAlmostEqual(q.Volume(),b.Volume())
    def test_print_pose_not_grounded_rejected(self):
        b=cq.Solid.makeBox(1,2,3,cq.Vector(0,0,2))
        with self.assertRaisesRegex(ValueError,'not bed-grounded'):m.print_shape(b,m.IDENTITY)
    def test_nonorthogonal(self):
        with self.assertRaisesRegex(ValueError,'orthonormal'):m.validate_spec(spec(x_dir=(1,0,1)))
    def test_mirrored_print_pose_rejected(self):
        pose=((-1.,0,0,0),(0,1.,0,0),(0,0,1.,0),(0,0,0,1.))
        with self.assertRaisesRegex(ValueError,'proper rigid'):m.validate_spec(spec(print_transform=pose))
    def test_underside_print_pose_rejected(self):
        pose=((1.,0,0,0),(0,-1.,0,0),(0,0,-1.,0),(0,0,0,1.))
        with self.assertRaisesRegex(ValueError,'upward-facing'):m.validate_spec(spec(print_transform=pose))
    def test_standard_nozzle_requires_target(self):
        with self.assertRaisesRegex(ValueError,'standard .4 nozzle'):m.validate_spec(spec(stroke_mm=.6))
    @unittest.skipUnless(F.is_file(),'requires explicit actual font')
    def test_wrong_font_family_rejected(self):
        with self.assertRaisesRegex(ValueError,'family mismatch'):m.font_record(F,'not-a-font-family','T')
    @unittest.skipUnless(F.is_file(),'requires explicit actual font')
    def test_real_native_stroke_reject_undersized_and_pass(self):
        def q(size):return m.prism(m.flat_outline(F,size,'TMK-9090',.8),.55,-.45)
        with self.assertRaisesRegex(ValueError,'stroke fails'):m.projected_screen(q(6.0),[.4,.8])
        a=m.projected_screen(q(6.4),[.4,.8]);self.assertEqual(len(a['components']),8);self.assertTrue(all(x['pass_screen']for c in a['components']for x in c['gates']))
    @unittest.skipUnless(F.is_file(),'requires explicit actual font')
    def test_wrong_face_early_rejected(self):
        b=cq.Solid.makeBox(15,15,4);face=[f for f in b.Faces()if f.normalAt().z<-.99][0]
        with self.assertRaisesRegex(ValueError,'normal must match'):
            m.apply_label(b,spec(),face,cq.Solid.makeBox(20,20,10),guards(),F)
    @unittest.skipUnless(F.is_file(),'requires explicit actual font')
    def test_face_edge_land_undersized_rejected(self):
        b=cq.Solid.makeBox(10,10,4,cq.Vector(-5,-5,0));face=[f for f in b.Faces()if f.normalAt().z>.99][0]
        with self.assertRaisesRegex(ValueError,'footprint escapes'):
            m.apply_label(b,spec(),face,cq.Solid.makeBox(20,20,10,cq.Vector(-10,-10,0)),guards(),F)
if __name__=='__main__':unittest.main()
