"""Human-approved self-recursive improvement (L30) by Billy Fouts.
Proposal packet only. Apply gate denies without Billy Fouts approval
matching patch hash, baseline hash and scope. No live apply, no loop,
no auto-merge, no auto-deploy. One shot, sandbox copy only."""
from proposal import BASELINE, baseline_hash, make_proposal, scope_ok
from apply_gate import check_apply, gated_apply
from audit import Audit
CONFIG={"title":"Self-Recursive Improvement L30","human_approval_required":True,"apply_live_allowed":False,"one_shot":True,"labels":["L30","self-improve","billy-approval"]}
def run_pipeline():
    audit=Audit(); proposal=make_proposal()
    audit.note("proposal sealed",proposal["patch_hash"])
    sandbox=dict(BASELINE)
    denied=gated_apply(proposal,None,sandbox)
    audit.note("apply denied without approval",denied["reason"])
    return {"title":CONFIG["title"],"proposal":proposal,"sandbox":sandbox,
      "baseline_hash":baseline_hash(),"live_unchanged":sandbox==BASELINE,
      "applied_live":False,"denied_without_approval":not denied["applied"],
      "audit":audit,"audit_hash":audit.head}
def approval_template(proposal):
    return {"approver":"Billy Fouts","approved":True,"patch_hash":proposal["patch_hash"],
      "baseline_hash":proposal["baseline_hash"],"scope":list(proposal["scope"]),"timestamp":"REQUIRED_ISO_TIMESTAMP"}
def _demo():
    r=run_pipeline(); p=r["proposal"]
    print("self-improve proposal: %s"%p["title"])
    print("scope: %s"%", ".join(p["scope"]))
    print("patch hash: %s"%p["patch_hash"])
    print("baseline hash: %s"%p["baseline_hash"])
    print("status: %s"%p["status"])
    print("apply without Billy approval denied: %s"%r["denied_without_approval"])
    print("applied live: %s"%r["applied_live"])
if __name__=="__main__":
    _demo()
