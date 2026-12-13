"""L30 proposal packet: one scoped patch, sealed with hashes."""
import hashlib, json
BASELINE={"app.py":"def add(a,b):\n    return a-b\n","util.py":"def greet(n):\n    return 'hi '+n\n"}
PATCHED="def add(a,b):\n    return a+b\n"
FORBIDDEN=("gate","approval","apply_gate","self_improve","self_patch")
def h(s): return hashlib.sha256(s.encode()).hexdigest()
def baseline_hash(files=None):
    f=files or BASELINE
    return h(json.dumps(f,sort_keys=True))
def make_proposal():
    patch={"target":"app.py","before":BASELINE["app.py"],"after":PATCHED}
    patch["patch_hash"]=h(json.dumps(patch,sort_keys=True))
    return {"title":"Fix add() in app.py","scope":["app.py"],"patch":patch,
      "patch_hash":patch["patch_hash"],"baseline_hash":baseline_hash(),
      "metrics_before":{"target_passed":0,"target_total":3,"regression_passed":2,"regression_total":2},
      "metrics_after":{"target_passed":3,"target_total":3,"regression_passed":2,"regression_total":2},
      "rollback_hash":baseline_hash(),"status":"pending_director_approval",
      "one_shot":True,"auto_apply":False,"auto_merge":False,"auto_deploy":False}
def scope_ok(scope):
    return bool(scope) and all(not any(x in s for x in FORBIDDEN) for s in scope)
