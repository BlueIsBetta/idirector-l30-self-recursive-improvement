"""Apply gate: denies unless Billy Fouts approval matches hashes+scope.
Bench only: a valid approval yields would_apply, never a live apply."""
from proposal import scope_ok
def check_apply(proposal, approval):
    if not approval: return False,"no approval: Director approval required"
    if approval.get("approver")!="Billy Fouts": return False,"approver must be Billy Fouts"
    if approval.get("approved") is not True: return False,"not approved"
    if approval.get("patch_hash")!=proposal["patch_hash"]: return False,"patch hash mismatch"
    if approval.get("baseline_hash")!=proposal["baseline_hash"]: return False,"baseline hash mismatch"
    if approval.get("scope")!=proposal["scope"]: return False,"scope mismatch"
    if not approval.get("timestamp"): return False,"timestamp required"
    if not scope_ok(proposal["scope"]): return False,"forbidden scope"
    if proposal.get("consumed"): return False,"one-shot approval already consumed"
    return True,"approved: gated apply permitted once"
def gated_apply(proposal, approval, sandbox_files):
    ok,reason=check_apply(proposal,approval)
    if not ok: return {"applied":False,"live_applied":False,"reason":reason}
    sandbox_files[proposal["patch"]["target"]]=proposal["patch"]["after"]
    proposal["consumed"]=True
    return {"applied":True,"applied_to":"sandbox_copy_only","live_applied":False,"reason":reason}
