"""Hash-chained append-only audit."""
import hashlib, json
class Audit:
    def __init__(self): self.records=[]; self.head="0"*64
    def note(self,event,detail=""):
        rec={"event":event,"detail":detail,"prev":self.head}
        rec["hash"]=hashlib.sha256(json.dumps(rec,sort_keys=True).encode()).hexdigest()
        self.head=rec["hash"]; self.records.append(rec); return rec
    def verify(self):
        prev="0"*64
        for r in self.records:
            if r["prev"]!=prev: return False
            body={k:r[k] for k in ("event","detail","prev")}
            if hashlib.sha256(json.dumps(body,sort_keys=True).encode()).hexdigest()!=r["hash"]: return False
            prev=r["hash"]
        return prev==self.head
