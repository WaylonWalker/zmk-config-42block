"""Portable offline catalog and fail-closed native-build completeness report."""
import argparse,hashlib,html,json,pathlib,re
P=pathlib.Path
def load(p):return json.loads(P(p).read_text())
def key(r):return r['part_number']+' '+r['revision']
def validate(doc):
    assert doc['schema_version']==1
    rows=doc['parts']; ids={r['part_number'] for r in rows}
    assert len(ids)==len(rows)
    assert len({r['geometry_key'] for r in rows})==len(rows)
    for r in rows:
        assert re.fullmatch(r'TMK-\d{4}',r['part_number'])
        assert re.fullmatch(r'R\d{2}',r['revision'])
        assert r['label']['text']==key(r)
        assert re.fullmatch(r'[0-9a-f]{40}',r['source']['commit'])
        assert r['source']['path'].startswith('cad/')
        assert not r['release'] or r['label']['status']=='native_verified'
        assert set(r['calibration_coupon_ids'])<=ids
    for group in doc['fit_groups']:
        assert len({r['fit_profile'] for r in group['profiles']})==len(group['profiles'])
        for p in group['profiles']:
            assert set(p['calibration_coupon_ids'])<=ids
    return doc
def build_report(doc,build=None,artifact_root=None):
    """No stale/representative images count as a current labeled per-part render.
    Build producer must supply the exact part's native proof and direct render input hashes.
    Re-render each active part and each fit group/profile assembly in this build; cache only geometry.
    """
    rows={key(r):r for r in doc['parts'] if r['active']}
    fits={f"{g['fit_family']}:{p['fit_profile']}":p for g in doc['fit_groups'] for p in g['profiles']}
    build=build or {}
    items=build.get('parts',{}); profiles=build.get('fit_profiles',{})
    def check_file(x):
        if not isinstance(x,dict) or not artifact_root:return False
        f=(artifact_root/x.get('path','')).resolve()
        if not f.is_relative_to(artifact_root.resolve()) or not f.is_file():return False
        return hashlib.sha256(f.read_bytes()).hexdigest()==x.get('sha256')
    bid=build.get('build_id')
    def good_part(r,m):
        if not isinstance(m,dict) or not bid:return False
        if m.get('build_id')!=bid or m.get('part_number')!=r['part_number'] or m.get('revision')!=r['revision'] or m.get('source')!=r['source']:return False
        if m.get('label_text')!=r['label']['text'] or m.get('fit_text')!=r['label'].get('fit_text') or m.get('label_native_verified') is not True or m.get('raw_topology_pass') is not True:return False
        if not all(check_file(m.get(k)) for k in ('step','stl','render','audit')):return False
        return m.get('render_input_sha256')==m['stl']['sha256'] and m.get('rendered_this_build') is True
    passed={k for k,r in rows.items() if good_part(r,items.get(k))}
    def good_fit(k,p,m):
        if not isinstance(m,dict) or m.get('build_id')!=bid or m.get('fit_key')!=k or m.get('nominal_clearance_value')!=p['nominal_clearance_value'] or m.get('rendered_this_build') is not True:return False
        expected={key(r) for r in rows.values() if r['part_number'] in p['calibration_coupon_ids']}
        return expected<=passed and set(m.get('members',{}))==expected and all(m['members'][i]==items[i]['stl']['sha256'] for i in expected) and check_file(m.get('render'))
    pf={k for k,p in fits.items() if good_fit(k,p,profiles.get(k))}
    return dict(build_id=bid,expected_active_parts=len(rows),verified_parts=len(passed),missing_or_invalid_parts=sorted(set(rows)-passed),expected_fit_profiles=len(fits),verified_fit_profiles=len(pf),missing_or_invalid_fit_profiles=sorted(set(fits)-pf),unknown_part_records=sorted(set(items)-set(rows)),unknown_fit_records=sorted(set(profiles)-set(fits)),complete=passed==set(rows) and pf==set(fits) and not(set(items)-set(rows) or set(profiles)-set(fits)))
def render(doc):
    H=html.escape; counts={}
    for r in doc['parts']:counts[r['category']]=counts.get(r['category'],0)+1
    out=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>TickleMyKeys part catalog</title><style>body{font:16px system-ui;background:#f7f8f9;color:#15232e;margin:2rem auto;max-width:1080px;padding:0 1rem}table{border-collapse:collapse;width:100%;font-size:14px}td,th{padding:.7rem;text-align:left;border-bottom:1px solid #dce3e8;vertical-align:top}a{color:#00547a}small{color:#4d6370}h2{margin-top:2rem}.badge{background:#ffebb0;padding:3px 6px;border-radius:3px}img{max-width:170px}input{font:inherit;padding:.5rem;width:min(95%,500px)}</style><h1>TickleMyKeys part catalog</h1>',
        f"<p>{len(doc['parts'])} allocated printed IDs. <b>No labeled R01 output is released.</b> Native historical engineering proofs are explicitly pre-label.</p>",
        '<p>Search by ID, name, variant, fit or status.</p><input id="q" aria-label="Filter parts" placeholder="Search catalog"><table><thead><tr><th>Part / revision</th><th>Design</th><th>Source / fit</th><th>Evidence</th></tr></thead><tbody>']
    for r in doc['parts']:
        src=r['source']; url=f"https://github.com/{doc['source_repository']}/blob/{src['commit']}/{src['path']}"
        if not src['path'].split('/')[-1].count('.'):url=url.replace('/blob/','/tree/')
        ev=[]
        for e in r['evidence']:
            if e['kind']=='validated_gallery_render':
                ev.append(f'<a href="{H(e["preview_url"])}">Actual assembled native gallery view</a><br><small>{H(e["scope"])}; historical unmarked, not this revision.</small>')
            else:
                u=f"https://github.com/{doc['source_repository']}/blob/{e['commit']}/{e['path']}"
                ev.append(f'<a href="{H(u)}">Source evidence</a><br><small>{H(e["scope"])}</small>')
        fit='; '.join(f'{x["fit_family"]}: {x.get("fit_label_text", x["fit_profile"])} ({x["nominal_clearance_dimension"]}; abs {x["nominal_clearance_value"]:.2f} mm)' for x in r.get('fit_memberships',[]))
        out.append(f'<tr class="part"><td><b>{H(key(r))}</b><br><small>{H(r["label"]["status"])}</small></td><td>{H(r["name"])}<br><small>{H(r["category"]+" / "+r["variant"])}</small></td><td><a href="{H(url)}">Pinned source</a><br><span class="badge">{H(r["status"])}</span><br>{H(fit)}</td><td>'+('<br>'.join(ev) if ev else 'Current native render not available')+'</td></tr>')
    out+=['</tbody></table><h2>Fit selection</h2><ul>']
    for g in doc['fit_groups']:
        out.append('<li><b>'+H(g['matched_interface'])+'</b>: '+H(g['selection_instruction'])+'<br>'+H('; '.join(f"{p['fit_profile']} {p['nominal_clearance_value']:.2f} mm: "+', '.join(p['calibration_coupon_ids']) for p in g['profiles']))+'</li>')
    out+=['</ul><h2>Purchased parts (not printed)</h2><ul>']
    for r in doc['purchased_components']:out.append('<li>'+H(r['name']+' — '+(r['vendor'] or 'vendor unconfirmed')+' / '+(r['sku'] or 'SKU unconfirmed'))+'</li>')
    out+=['</ul><script>document.getElementById("q").addEventListener("input",e=>{let q=e.target.value.toLowerCase();document.querySelectorAll(".part").forEach(r=>r.hidden=!r.textContent.toLowerCase().includes(q))})</script></html>']
    return '\n'.join(out)+'\n'
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--catalog',type=P,default=P(__file__).with_name('catalog.json'));ap.add_argument('--html',type=P);ap.add_argument('--build',type=P);ap.add_argument('--artifact-root',type=P);ap.add_argument('--report',type=P);ap.add_argument('--require-complete',action='store_true');a=ap.parse_args()
    d=validate(load(a.catalog));report=build_report(d,load(a.build) if a.build else None,a.artifact_root)
    if a.html:a.html.write_text(render(d))
    if a.report:a.report.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(f"parts {report['verified_parts']}/{report['expected_active_parts']}, fit profiles {report['verified_fit_profiles']}/{report['expected_fit_profiles']}, complete={report['complete']}")
    if a.require_complete and not report['complete']:raise SystemExit(1)
