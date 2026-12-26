"""Build the canonical native Porta John proof from repository source only."""
from pathlib import Path
import argparse, hashlib, json, os, shutil, subprocess, sys, tempfile

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'dec25-swarm'
FIX=ROOT/'dec25-followup'
RIM=ROOT/'dec25-rim-power'
HERE=Path(__file__).resolve().parent

def run(cwd, args, log):
    argv=[sys.executable,*map(str,args)]
    print('RUN', cwd.name, *args, flush=True)
    with log.open('a') as f:
        f.write('\nRUN '+str(args)+'\n'); f.flush()
        with subprocess.Popen(argv,cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                              text=True,bufsize=1) as p:
            for line in p.stdout:
                f.write(line); f.flush(); print(line,end='',flush=True)
            if p.wait(): raise RuntimeError(f'CAD command failed: {args}')
def copy_file(src,dst):
    assert src.is_file() and src.stat().st_size>0, src
    shutil.copy2(src,dst)
def jread(path): return json.loads(path.read_text())
def metadata_file(p): return dict(name=p.name, bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('part',choices=['left','right','center'])
    ap.add_argument('--scope',choices=['full','smoke'],default='full')
    ap.add_argument('--output',type=Path,required=True)
    a=ap.parse_args(); out=a.output.resolve(); out.mkdir(parents=True,exist_ok=True)
    log=out/f'{a.part}-build.log'
    count=21 if a.scope=='full' else 1
    with tempfile.TemporaryDirectory(prefix='native-cad-proof-') as tmp:
        work=Path(tmp); case=work/'case-full-42'; shutil.copytree(BASE/'case-full-42',case)
        # Every intermediate is rebuilt in a fresh directory: no downloaded CAD.
        run(case,['seam_native.py'],log)
        if a.part!='center':
            side=a.part
            run(case,['seam_upper_integration.py',side],log)
            run(case,['cap_rounded_integration.py',side],log)
            run(case,['lower_integration_v9.py',side,'--count',str(count),'--regenerate-tool'],log)
            lower=case/'lower-v9a-proof'
            proof=jread(lower/f'{side}-lower-{count}-proof.json')
            assert proof['valid_completed']==count and len(proof['rows'])==count and proof['final_valid_reload']
            assert max(proof['cap_added_mm3'],proof['cap_removed_mm3'])<1e-4
            assert all(abs(x['marker_retained_mm3']/x['marker_expected_mm3']-1)<1e-6 for x in proof['rows'])
            if a.scope=='full':
                run(case,['final_marker_guard.py',side],log)
                copy_file(lower/f'{side}-final-marker-guard.json',out/f'{side}-markers.json')
            # Latest original inner rim native operation, from audited source checkpoint.
            copy_file(RIM/'cap_rim_chamfer.py',case/'cap_rim_chamfer.py')
            run(case,['cap_rim_chamfer.py',side,'--source-step',lower/f'{side}-lower-{count}.step'],log)
            rim=case/'rim-chamfer-proof'
            copy_file(rim/f'{side}-rim-chamfer-v1.step',out/f'{side}.step')
            copy_file(rim/f'{side}-rim-chamfer-v1.stl',out/f'{side}.stl')
            copy_file(lower/f'{side}-lower-{count}-proof.json',out/f'{side}-cut-proof.json')
            copy_file(rim/f'{side}-chamfer-proof.json',out/f'{side}-rim-proof.json')
            # Full source-native regular and stacked thumb routes on both hands.
            if a.scope=='full':
                route=work/f'{side}-regular'; stage=ROOT/f'dec26-{side}-rows'
                entry='build_regular_rows.py' if side=='right' else 'build_left_regular_rows.py'
                run(stage,[entry,'--input-native-case',out/f'{side}.step','--out',route],log)
                rproof=jread(route/'build-report.json')
                assert rproof['valid'] and rproof['solids']==1
                stem='right-all-regular-miter' if side=='right' else 'left-all-regular-miter-all-source-floor'
                copy_file(route/f'{stem}.step',out/f'{side}.step')
                copy_file(route/f'{stem}.stl',out/f'{side}.stl')
                copy_file(route/'build-report.json',out/f'{side}-regular-routing-proof.json')
                thumb=work/f'{side}-thumb'
                run(ROOT/'dec26-thumb-stacked-right',['build_thumb_stacked.py','--side',side,'--input-native-case',out/f'{side}.step','--out',thumb],log)
                tp=jread(thumb/'build-report.json')
                assert tp['valid'] and tp['solids']==1 and abs(tp['actual_seat_delta_mm3'])<1e-5
                assert tp['tool_guard']['switch_seat_tool_overlap_mm3']==0
                assert all(g['mm3']==0 for g in tp['tool_guard']['marker_tool_overlaps'])
                copy_file(thumb/f'{side}-regular-thumb-stacked-miter.step',out/f'{side}.step')
                copy_file(thumb/f'{side}-regular-thumb-stacked-miter.stl',out/f'{side}.stl')
                copy_file(thumb/'build-report.json',out/f'{side}-thumb-routing-proof.json')
        else:
            b=work/'center-battery-door';p=work/'center-power';t=work/'center-roof-orientation'
            shutil.copytree(BASE/'center-battery-door',b)
            shutil.copytree(BASE/'center-power',p)
            shutil.copytree(FIX/'center-transverse',t)
            # Rebuild native predecessor for exact material-equivalence audit.
            run(b,['center_stage.py','--native-stock',case/'seam-proof/center-stock.step','--out','ci-out'],log)
            run(p,['power.py'],log)
            run(p,['power_integrate.py','--center-native',b/'ci-out/center-stage.step','--power-native','power-v2-True.step','--out','ci-out'],log)
            copy_file(case/'seam-proof/center-stock.step',t/'native-center-stock.step')
            copy_file(p/'ci-out/center-with-power.step',t/'prior-native-center.step')
            copy_file(p/'ci-out/power-tool-positioned.step',t/'power-tool-positioned.step')
            run(t,['rebuild_center_transverse.py'],log)
            # Source-equivalent original rim + center crossover successor.
            # Recreate the sibling native dependency tree, without original or downloaded CAD.
            geom=work/'porta-geometry'; shutil.copytree(case,geom)
            copy_file(RIM/'cap_rim_chamfer.py',geom/'cap_rim_chamfer.py')
            run(geom/'lower-v9a',['assemble_negative_v9.py','generated-native-negative.step'],log)
            run(geom,['cap_well_round.py'],log)
            cc=work/'center-equivalent'; shutil.copytree(ROOT/'dec26-center-equivalent',cc)
            run(cc,['center_propagation.py'],log)
            run(cc,['direct_equivalent_rim.py'],log)
            # The direct chamfer script can stop with a diagnostic; require actual outputs
            # and exact local native material, then independently audit final raw export below.
            proof=jread(cc/'out/direct-equivalent-audit.json')
            assert max(abs(g['missing'])+abs(g['extra']) for g in proof['local_exact_difference'])<1e-5
            assert proof['raw']['topology_pass']
            run(cc,['final_equiv_gates.py'],log)
            eq=jread(cc/'out/final-native-equivalence.json')
            assert eq['both_differences_valid'] and max(abs(eq['old_minus_new_mm3']),abs(eq['new_minus_old_mm3']))<1e-5
            copy_file(cc/'out/center-native-equivalent-rim-review.step',out/'center.step')
            copy_file(cc/'out/center-native-equivalent-rim-RAW-REVIEW.stl',out/'center.stl')
            copy_file(cc/'out/direct-equivalent-audit.json',out/'center-cut-proof.json')
            copy_file(cc/'out/final-native-equivalence.json',out/'center-equivalence.json')
            # Separate native holder/grip print candidates, not OEM switch model.
            power=work/'power-holder';shutil.copytree(RIM/'power-holder',power)
            run(power,['power_holder.py'],log)
            run(power,['assemble_power.py'],log)
            pa=jread(power/'out/power-assembly-audit.json')
            assert pa['holder_raw_mesh']['topology_pass'] and pa['grip_raw_mesh']['topology_pass']
            assert abs(pa['holder_center_overlap_mm3'])<1e-5
            for name in ['holder','grip']:
                copy_file(power/f'out/{name}-RAW-PRINT-CANDIDATE.stl',out/f'power-{name}.stl')
                copy_file(power/f'out/{name}-local.step',out/f'power-{name}.step')
                copy_file(power/f'out/power-{name}-installed.stl',out/f'power-{name}-installed.stl')
            copy_file(power/'out/power-assembly-audit.json',out/'power-holder-proof.json')
    import importlib.util
    spec=importlib.util.spec_from_file_location('raw_audit',HERE/'raw_audit.py')
    audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
    m=audit.audit(out/f'{a.part}.stl');(out/f'{a.part}-raw-mesh.json').write_text(json.dumps(m,indent=2))
    assert m['topology_pass'],m
    if a.part=='center':
        for n in ('holder','grip'):
            q=audit.audit(out/f'power-{n}.stl');(out/f'power-{n}-raw-mesh.json').write_text(json.dumps(q,indent=2));assert q['topology_pass'],q
    (out/f'{a.part}-build-metadata.json').write_text(json.dumps(dict(
        source_commit=os.environ.get('GITHUB_SHA','local source snapshot'),design='canonical joined Porta John 42',
        part=a.part,scope=a.scope,lower_keys_per_side=count,source_only=True,
        routing_stage=('regular and stacked thumb' if a.part in ('left','right') else 'center crossover') if a.scope=='full' else 'smoke baseline',
        status='native engineering proof, NOT manufacturing release',
        limitations='wire routing, controller, fasteners, covers, physical printing and fit not fully integrated; topology is not an exhaustive self-intersection test',
        artifacts=[metadata_file(p) for p in sorted(out.iterdir()) if p.is_file() and p!=log]),indent=2))
if __name__=='__main__':main()
