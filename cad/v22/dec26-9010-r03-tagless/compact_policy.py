"""Prospective exact compact identity policy; NOT legacy or current admission."""
import hashlib,json,re
from pathlib import Path
IDENTITY='TMK-9010 R03'; TEXT='9010-R03'; POLICY='part_specific_monoline_no_fit_v1'
def need(ok,msg):
    if not ok:raise ValueError(msg)
def read_config():
    return json.loads(Path(__file__).with_name('parameters.json').read_bytes())
def canonical_sha(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()
def check_identity(cfg,design):
    """Compare to registry reserved design, not a generic compact suffix parser."""
    need(cfg==read_config(),'exact authored parameter file required')
    need(cfg['identity']==IDENTITY and cfg['printed_text']==TEXT and cfg['compact_policy']==POLICY and cfg['fit_profile'] is None,'wrong exact compact interpretation')
    need(design.get('part_number')=='TMK-9010' and design.get('revision')=='R03' and design.get('geometry_key')=='calibration-9010:coupon','wrong reserved part/revision/geometry')
    need(design.get('historical_import')is False and design.get('release')is False,'historical or release design rejected')
    need(design.get('parameters')==cfg and design.get('parameters_sha256')==canonical_sha(cfg),'wrong immutable reserved parameters')
    need(design.get('source',{}).get('path')==cfg['feature_source_path'],'wrong native feature source')
    f=design.get('fit',{});need(set(f)=={'clearance_unit','fit_display_profile','fit_family','fit_memberships','fit_profile','nominal_clearance_dimension','nominal_clearance_value','nominal_reference','signed_delta','signed_delta_unit'} and all(v is None for v in f.values()),'no fit implied by mark')
    return {'canonical_identity':IDENTITY,'actual_printed_text':TEXT,'policy':POLICY,'fit_profile':None,'meaning':'TMK catalog namespace for this exact part; no fit value encoded','native_admission':False,'release':False}
def require_local_receipt(rec,expected_design_sha):
    """Future local diagnostic gate; always independent from export admission."""
    need(isinstance(expected_design_sha,str) and re.fullmatch('[0-9a-f]{64}',expected_design_sha),'explicit design digest required')
    need(rec.get('scope')=='local-native-diagnostic-no-export' and rec.get('identity')==IDENTITY and rec.get('design_sha256')==expected_design_sha,'wrong local diagnostic identity/source')
    need(rec.get('printed_text')==TEXT and rec.get('status')=='local_native_pass' and rec.get('glyph_count')==8 and rec.get('postlabel_material_verified')is True and rec.get('side_wall_verified')is True and rec.get('native_report_verified')is True and rec.get('section_verified')is True,'incomplete native local mark evidence')
    need(rec.get('physical_release')is False and rec.get('exported')is False,'local diagnostic cannot admit artifacts')
    return False # No scope expansion to existing producer/registry/native admission.
