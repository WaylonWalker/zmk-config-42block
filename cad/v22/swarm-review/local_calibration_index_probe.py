"""Run index closure/status scenarios on the actual locally built calibration.

Artifact API records are explicitly local fixtures, not remote GitHub records.
No fake download claims or product geometry substitution. Tamper only a copy.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from datetime import datetime, timedelta, timezone
from importlib.metadata import version
import argparse,json,platform,shutil
from review_index import process,load,write
from validation_policy import digest


def run(calibration, output):
    m=load(calibration/"manifest.json");rev=m["source_revision"];rid=m["run_id"]
    assert m["product"]=="calibration" and m["validation_state"]=="verified"
    name=f"calibration-native-review-{rev[:12]}"
    def api(n,i):
        return {"name":n,"id":i,"expired":False,
                "expires_at":(datetime.now(timezone.utc)+timedelta(days=1)).isoformat(),
                "workflow_run":{"id":int(rid),"head_sha":rev}}
    outcomes=[]
    with TemporaryDirectory(prefix="actual-calibration-index-probe-")as t:
        root=Path(t)
        for scenario,expected,records,result,tamper in (
            ("actual-success",["calibration"],[api(name,1)],"success",False),
            ("missing-joined42",["calibration","joined42"],[api(name,1)],"failure",False),
            ("failed-joined42-diagnostic",["calibration","joined42"],[api(name,1),api(f"joined42-native-diagnostic-{rev[:12]}",2)],"failure",False),
            ("tampered-actual-calibration-copy",["calibration"],[api(name,1)],"success",True),
        ):
            d=root/scenario;incoming=d/"incoming";incoming.mkdir(parents=True);docs=d/"docs";docs.mkdir()
            f=shutil.copytree(calibration,incoming/name)
            if tamper:
                p=f/"print/calibration/gap-0p15-coprint.stl"
                with p.open("ab")as stream:stream.write(b"\0")
            a=process(incoming,d/"review",d/"gallery",records,docs,expected,rev,rid,
                      "local-fixture/no-remote-artifacts",result,"success")
            outcomes.append(dict(scenario=scenario,expected_count=a["expected_count"],verified_count=a["verified_count"],
                partial_count=a["partial_count"],failed_count=a["failed_count"],missing_count=a["missing_count"],
                invalid_count=a["invalid_count"],complete=a["complete"],
                products={p:{"state":r["state"],"validation":r["validation"],
                             "closure":r.get("package_closure_passed",False)} for p,r in a["products"].items()}))
    assert outcomes[0]["complete"] and outcomes[0]["verified_count"]==1
    assert outcomes[1]["missing_count"]==1 and not outcomes[1]["complete"]
    assert outcomes[2]["failed_count"]==1 and not outcomes[2]["complete"]
    assert outcomes[3]["invalid_count"]==1 and not outcomes[3]["complete"]
    report={"scope":"Actual local source-native calibration artifact and separate tampered copy. API identities are explicit synthetic local QA fixtures, no GitHub run or remote links were observed.",
            "source_revision":rev,"local_run_id":rid,"source_tracked_dirty":m["source_tracked_dirty"],
            "review_code_sha256":m["review_code_sha256"],"python":platform.python_version(),
            "cadquery":version("cadquery"),"cadquery_ocp":version("cadquery-ocp"),
            "product_inventory_sha256":digest(calibration/"SHA256SUMS"),
            "actual_independent_summary":m["independent_validation"],"outcomes":outcomes}
    write(output,report);print(json.dumps(report,indent=2))


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("calibration",type=Path);p.add_argument("--out",type=Path,required=True);a=p.parse_args();run(a.calibration,a.out)
