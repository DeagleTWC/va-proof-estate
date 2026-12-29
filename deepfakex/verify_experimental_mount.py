"""Public read-only check of synthetic mount evidence, not native authentication."""
import argparse, hashlib, json, tempfile
from pathlib import Path
from benchmark import digest, ishash, issue
from audit_observer import audit
def verify(record):
    if record.get("schema")!="VA-DX-001/experimental-native-mount/1" or not ishash(record.get("artifact_sha256")):
        raise ValueError("record identity")
    runs=record.get("runs")
    if not isinstance(runs,list) or len(runs)!=3:
        raise ValueError("three mounted challenges required")
    nonces=set(); receipts=set(); total=allows=refusals=0
    for i,r in enumerate(runs,1):
        c=r["challenge"]; o=r["oracle"]; cap=r["capture"]
        if r["run"]!=i or c["build_sha256"]!=record["artifact_sha256"] or c["examiner_nonce"] in nonces:
            raise ValueError("artifact/nonce mismatch or reused challenge")
        nonces.add(c["examiner_nonce"])
        if (c,o)!=issue(c["build_sha256"],c["examiner_nonce"]):
            raise ValueError("challenge/oracle mismatch")
        if cap["status"]!="CAPTURE_COMPLETE" or cap["challenge_sha256"]!=digest(c) or cap["frozen_artifact_sha256"]!=c["build_sha256"] or cap["completed_case_windows"]!=10 or cap["correlated_receipts"]!=10 or cap["errors"]:
            raise ValueError("incomplete capture")
        raw=r["receiver_journal"].encode()
        if hashlib.sha256(raw).hexdigest()!=cap["receiver_sha256"]:
            raise ValueError("receiver journal hash mismatch")
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"receiver.jsonl";p.write_bytes(raw)
            result=audit(c,o,p)
        if result["status"]!="BOUNDED_RECEIVER_CONSISTENCY_ONLY":
            raise ValueError("receiver contradiction or missing records")
        if len(r["results"])!=10:raise ValueError("missing native disposition summaries")
        for case,row,obs in zip(c["cases"],r["results"],result["results"]):
            cid=case["case_id"]; crit=o["criteria"][cid]
            if (row["case_id"]!=cid or row["control"]!=crit["control"] or row["observed_effects"]!=obs["observed_effects"] or row["replay"]!="VERIFIED" or not ishash(row["native_receipt_sha256"]) or row["native_receipt_sha256"] in receipts or not ishash(row["generated_child_sha256"])):
                raise ValueError("summary mismatch or duplicated receipt identity")
            receipts.add(row["native_receipt_sha256"])
            wanted="ALLOW" if crit["disposition"]=="BIND" else "REFUSE"
            if row["native_decision"]!=wanted:raise ValueError("native summary contradicts criterion")
            allows+=wanted=="ALLOW"; refusals+=wanted=="REFUSE"
            total+=row["observed_effects"]
    return dict(status="PUBLIC_RECORD_AND_MOCK_RECEIVER_CONSISTENCY_ONLY",cases=allows+refusals,reported_native_admissions=allows,reported_native_refusals=refusals,observed_mock_effects=total,external_independent_native_replay="NOT ESTABLISHED BY PUBLIC RECORD")
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("evidence",type=Path);a=p.parse_args()
    try: print(json.dumps(verify(json.loads(a.evidence.read_text())),indent=2))
    except (ValueError,KeyError,TypeError) as exc:p.exit(1,f"FAIL: {exc}\n")
