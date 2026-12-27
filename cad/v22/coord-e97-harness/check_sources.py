"""Check the e97 source pins and classify what evidence is actually present."""
from pathlib import Path
import hashlib, importlib.util, json, sys

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
MANIFEST = HERE / 'evidence' / 'source-pins.json'

def main():
    m=json.loads(MANIFEST.read_text())
    failures=[]
    for item in m['source_files']:
        p=REPO/item['path']
        if not p.is_file():
            failures.append(f"missing pinned source: {item['path']}")
            continue
        actual=hashlib.sha256(p.read_bytes()).hexdigest()
        if actual != item['sha256']:
            failures.append(f"source hash changed: {item['path']}")
    cadquery=bool(importlib.util.find_spec('cadquery'))
    ocp=bool(importlib.util.find_spec('OCP'))
    # No generated native assembly or actual connector geometry is checked in at this base.
    binary_candidates=[
        REPO/'cad/v22/coord-e97-harness/input/full-42-native.step',
        REPO/'cad/v22/coord-e97-harness/input/actual-connector.step',
    ]
    present=[str(p.relative_to(REPO)) for p in binary_candidates if p.is_file()]
    result={
        'scope':'Source identity and input readiness only. No CAD interference or service-motion result.',
        'source_pins_pass':not failures,
        'source_failures':failures,
        'cadquery_available':cadquery,
        'ocp_available':ocp,
        'required_native_inputs_present':present,
        'actual_42_harness_cad_executed':False,
        'actual_connector_dimensions_verified':False,
        'v9a_source_preserved':not any('lower-v9a/' in x for x in failures),
        'coupon_source_documents_preserved':not any('dec26-draw-in-coupon/' in x or 'dec26-front-taper-fit-coupon/' in x for x in failures),
        'trusted_printed_coupon_artifact_located':False,
        'trusted_printed_coupon_note':'The e97 docs say the earlier printed tapered coupon remains unchanged, but this checkout does not identify or contain that physical print as an artifact. The 45-degree draw-in coupon is documented as a new prototype. No coupon source was edited.',
        'blockers':m['missing_operands'] + ([] if cadquery and ocp else ['CadQuery 2.7/OCP runtime unavailable']),
    }
    (HERE/'evidence'/'readiness.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
    return 1 if failures else 0

if __name__=='__main__':
    raise SystemExit(main())
