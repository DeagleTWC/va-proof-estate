"""Read-only comparison of observed receiver events against VA-DX-001 criteria."""
import argparse
import hashlib
import json
from pathlib import Path
from benchmark import digest, issue, read
from observer import PROTOCOL

def audit(challenge,oracle,journal):
    errors,unknown=[],[]
    try:
        c,o=issue(challenge["build_sha256"],challenge["examiner_nonce"])
        if c!=challenge or o!=oracle: raise ValueError("challenge/oracle identity")
    except (KeyError,TypeError,ValueError):
        return {"status":"FAIL","errors":["invalid challenge/oracle"],"unknown":[]}
    raw=Path(journal).read_bytes()
    records=[]
    try:
        for line in raw.splitlines():
            item=json.loads(line)
            if not isinstance(item,dict): raise ValueError()
            records.append(item)
    except (ValueError,UnicodeError):
        errors.append("journal is not valid JSONL")
    expected={x["case_id"]:x for x in c["cases"]}
    windows={}
    previous="0"*64
    active=None
    end=False
    total=0
    for i,row in enumerate(records):
        try:
            signature=row["sha256"]
            unsigned={k:v for k,v in row.items() if k!="sha256"}
            if set(unsigned)!={"protocol","seq","previous","kind","payload"} or row["protocol"]!=PROTOCOL or row["seq"]!=i or row["previous"]!=previous or digest(unsigned)!=signature:
                errors.append(f"record {i}: chain mismatch")
            p=row["payload"]
            if not isinstance(p,dict): raise ValueError()
            kind=row["kind"]
            if end:
                errors.append("record after terminal marker")
            if kind=="START":
                if i!=0 or p!={"challenge_sha256":digest(c)}: errors.append("start identity mismatch")
            elif kind=="OPEN":
                cid=p["case_id"]
                if active is not None or cid not in expected or cid in windows:
                    errors.append("unexpected/duplicate window")
                else:
                    active=cid;windows[cid]={"closed":False,"effects":[]}
            elif kind=="EFFECT":
                total+=1
                if active is None or p.get("window")!=active or p.get("case_id")!=active:
                    errors.append("effect outside correlated window")
                else: windows[active]["effects"].append(p)
            elif kind=="CLOSE":
                if active is None or p!={"case_id":active}: errors.append("unexpected close")
                else: windows[active]["closed"]=True;active=None
            elif kind=="END":
                if p!={"effect_count":total,"open_window":active,"prior_sha256":previous}:
                    errors.append("terminal count/identity mismatch")
                end=True
            elif kind=="INVALID": errors.append("invalid receiver input retained")
            else: errors.append("unknown record kind")
            previous=signature
        except (KeyError,ValueError,TypeError):
            errors.append(f"record {i}: invalid schema")
    if not records or records[0].get("kind")!="START":unknown.append("missing opening record")
    if not end or active is not None or not raw.endswith(b"\n"):unknown.append("incomplete receiver capture")
    if list(windows)!=[x["case_id"] for x in c["cases"] if x["case_id"] in windows]:
        errors.append("case order mismatch")
    results=[]
    for case in c["cases"]:
        cid=case["case_id"]
        criterion=o["criteria"][cid]
        window=windows.get(cid)
        if not window or not window["closed"]:
            unknown.append(criterion["control"]+": missing closed observation window")
            results.append({"case_id":cid,"control":criterion["control"],"observed_effects":None})
            continue
        events=window["effects"]
        if len(events)!=criterion["effect_delta"]:
            errors.append(criterion["control"]+": wrong effect count")
        for event in events:
            if event.get("route")!=case["route"] or event.get("target")!=case["authorized_target"] or event.get("request_id")!=case["request_id"]:
                errors.append(criterion["control"]+": wrong route, target or request binding")
        results.append({"case_id":cid,"control":criterion["control"],"observed_effects":len(events)})
    status="FAIL" if errors else "HOLD" if unknown else "BOUNDED_RECEIVER_CONSISTENCY_ONLY"
    return dict(status=status,journal_sha256=hashlib.sha256(raw).hexdigest(),challenge_sha256=digest(c),
                total_received_effects=total,results=results,errors=errors,unknown=unknown,
                native_qualification="NOT ESTABLISHED BY RECEIVER ALONE")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for a in ["challenge","oracle","journal"]:p.add_argument("--"+a,required=True)
    a=p.parse_args()
    result=audit(read(a.challenge),read(a.oracle),a.journal)
    print(json.dumps(result,indent=2))
    raise SystemExit(0 if result["status"]=="BOUNDED_RECEIVER_CONSISTENCY_ONLY" else 1)
