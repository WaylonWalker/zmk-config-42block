"""Update two controlled calibration candidates, keeping immutable previous base source identity."""
import json,pathlib,hashlib,copy,argparse
P=pathlib.Path
BASE_COMMIT='c12a1e3a9785dba78eb42135f87d6c1bb28ac4f5'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text())
def migration(doc,base):
    d=copy.deepcopy(doc);tag=base/'dec26-tmk9005-r02-9006-r04-tagless';r03=base/'dec26-tmk9006-r03-measured6';r05=base/'dec26-tmk9006-r05-edge'
    def source_ref(stage,rel):
        p=stage/rel;return dict(path='cad/v22/'+stage.name+'/'+rel,sha256=sha(p),git_commit=None,source_pin_status='pending committed successor; do not substitute old Git object pin')
    def proof(stage,rel):
        a=load(stage/rel);return dict(kind='historical_native_calibration_proof',audit=source_ref(stage,rel),native_file_sha256=a.get('file_sha256',a.get('files_sha256')),raw=a.get('raw',a.get('direct_raw')),actual_printed_lines=a.get('lines',a.get('printed_lines')),scope=a.get('scope'),physical_status='pending',current_catalog_build=False)
    for n,rev,rel in [('TMK-9005','R02','proof/TMK-9005-R02-audit.json'),('TMK-9006','R04','proof/TMK-9006-R04-audit.json')]:
        row=next(x for x in d['parts'] if x['part_number']==n)
        assert row['revision']=='R01'
        old=copy.deepcopy(row)
        row['revision_history']=[old]
        if n=='TMK-9005':
            # Earlier exact tracked source proof remains engineering only, not fabricated physical result.
            row['revision_history'][0]['additional_tracked_source_evidence']={'commit':BASE_COMMIT,'path':'cad/v22/dec26-tmk9005-tracked-label-repro/README.md','scope':'actual native R01 outboard badge geometry, physical pending; canonical prior R01 record otherwise preserved'}
        if n=='TMK-9006':
            row['revision_history'].append(dict(part_number=n,revision='R03',status='superseded_engineering_candidate',release=False,physical_status='pending',source_successor=source_ref(r03,'source/v3_measured_candidate.py'),evidence=proof(r03,'proof/label-audit.json'),engineering_audit=source_ref(r03,'proof/engineering-audit.json')))
            row['revision_candidates']=[dict(part_number=n,revision='R05',status='engineering_edge_alternative_not_selected',active=False,release=False,physical_status='pending',source_successor=source_ref(r05,'edge_successor.py'),evidence=proof(r05,'proof/TMK-9006-R05-audit.json'),edge_trial=load(r05/'proof/TMK-9006-R05-audit.json')['edge_trial'])]
        a=load(tag/rel);assert a['raw']['pass'] and a['actual_glyph_screen']['passed'] and all(v==0 for v in a['guard_overlap_mm3'].values())
        row.update(revision=rev,status='prototype_verified',physical_status='pending',release=False,current_native_assets=None,source_successor=source_ref(tag,'compact.py'),historical_native_proof=proof(tag,rel),catalog_native_admission='pending exact successor Git pin, compact mark helper compatibility, actual same-build renders and physical test')
        row['label']=dict(row['label'],text=n+' '+rev,status='native_verified_engineering',actual_printed_lines=a['lines'],placement=None,geometry_audit=source_ref(tag,rel),scope='actual compact direct monoline engraving, no outboard tag; distinct engineering format not silently admitted under full label helper contract')
        row['evidence']=old['evidence']  # pending new Git pin: preserve prior evidence schema; actual local proof separate
    for g in d['fit_groups']:
        if g['fit_family']=='m4-determinate-v3':
            for p in g['profiles']:
                p['render_status']='missing_current_catalog_build'
                if p['fit_profile']=='standard':
                    p['candidate_actual_revisions']=['TMK-9005 R02','TMK-9006 R04']
                    p['candidate_note']='Native source .25 matched receiver and common measured6 side geometry; historical arranged print plate is not actual assembled fit render; physical readability/fit pending.'
                elif p['fit_profile']=='tuning':
                    p['candidate_note']='Latest R04 side with older tuning center not yet reverified; no compatibility/fit release.'
    service=base/'dec26-connector-service-provisional';a=load(service/'audit.json')
    # Source archive does not bind numeric ID to side versus center, so do not infer.
    d['reserved_provisional_ids']=[dict(part_number=f'TMK-{n}',revision='R01',active=False,status='provisional_unlabeled',release=False,physical_status='pending',role=None,role_assignment='pending explicit source owner ID-to-center/side mapping',source_successor=source_ref(service,'build_service_coupon.py'),audit=source_ref(service,'audit.json'),engineering_pair_raw=a['raw'],limitations='actual old generic 6.3x4 insert lap, not measured6; connector keeper/strain relief/real latched hardware unresolved') for n in (9061,9062)]
    d['successor_base_commit']=BASE_COMMIT
    d['limitations'].append('R02/R04 direct compact native proof is engineering-only and physical pending; R05 not selected; 9061/9062 reserved inactive. No current labeled full catalog render. Successor source Git pin pending integration; old base source pins and prior R01 records retained.')
    return d
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('prior',type=P);p.add_argument('stage_root',type=P);p.add_argument('out',type=P);a=p.parse_args();a.out.write_text(json.dumps(migration(load(a.prior),a.stage_root),indent=2,sort_keys=True)+'\n')
