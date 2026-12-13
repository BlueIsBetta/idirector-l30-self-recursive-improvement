"""L30 tests."""
from proposal import BASELINE, baseline_hash, make_proposal, scope_ok
from apply_gate import check_apply, gated_apply
from self_improve import approval_template, run_pipeline
def main():
    r=run_pipeline(); p=r["proposal"]
    def ok(name,cond): print(("PASS " if cond else "FAIL ")+name); assert cond,name
    ok("proposal packet hashes scope complete",bool(p["patch_hash"] and p["baseline_hash"] and p["scope"]==["app.py"]))
    ok("patch hash baseline hash distinct",p["patch_hash"]!=p["baseline_hash"])
    ok("baseline hash deterministic",baseline_hash()==p["baseline_hash"])
    ok("metrics improve target regression held",p["metrics_after"]["target_passed"]>p["metrics_before"]["target_passed"] and p["metrics_after"]["regression_passed"]==p["metrics_before"]["regression_passed"])
    ok("rollback hash exact baseline",p["rollback_hash"]==p["baseline_hash"])
    ok("apply denied without approval",r["denied_without_approval"] and r["live_unchanged"])
    ok("auto approval denied",not check_apply(p,{"approver":"auto","approved":True,"patch_hash":p["patch_hash"],"baseline_hash":p["baseline_hash"],"scope":p["scope"],"timestamp":"t"})[0])
    a=approval_template(p); a["timestamp"]="2026-12-12T18:00:00-06:00"
    bad=dict(a); bad["patch_hash"]="0"*64
    ok("mismatched patch hash denied",not check_apply(p,bad)[0])
    bad=dict(a); bad["baseline_hash"]="0"*64
    ok("mismatched baseline hash denied",not check_apply(p,bad)[0])
    bad=dict(a); bad["scope"]=["gate.py"]
    ok("mismatched scope denied",not check_apply(p,bad)[0])
    ok("forbidden gate approval self-mod scope denied",not scope_ok(["gate.py"]) and not scope_ok(["apply_gate.py"]) and scope_ok(["app.py"]))
    ok("no auto apply merge deploy loop",p["auto_apply"] is False and p["auto_merge"] is False and p["auto_deploy"] is False and p["one_shot"] is True)
    sandbox=dict(BASELINE); res=gated_apply(p,a,sandbox)
    ok("valid Billy approval applies sandbox copy only",res["applied"] and res["live_applied"] is False and sandbox["app.py"]!=BASELINE["app.py"])
    ok("one-shot second apply denied",not gated_apply(p,a,sandbox)[ "applied"])
    ok("audit hash chained verifies",r["audit"].verify())
    print("ALL TESTS RAN CLEAN")
if __name__=="__main__":
    main()
