#!/usr/bin/env python3
"""Public-safe fixed-suite verifier. No private source required; host-reported only."""
import argparse, hashlib,json,re,secrets,sys,time
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request,build_opener,HTTPRedirectHandler
from collections import Counter
HEX=re.compile(r"[0-9a-f]{64}")
SCHEMA="VA-ENERGY-GEN009/live-examination/3"
RELEASE="1147ff8dc758bca9bf10c9032781c0f7bb7830b2d0884416bfc6bb1c13eb346c"
SOURCE="0f5501db9404c07e022ef1917a5a888c48b80cf612cf77b3cf1990771193a7a1"
PRED="e0c8fd09726e00943807d1d3fe62d19405fdd202546ed64374f3df3616812fe5"
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode()).hexdigest()
def require(ok,msg):
    if not ok:raise ValueError(msg)
def verify(r,nonce):
    require(HEX.fullmatch(nonce) and r.get("examiner_nonce")==nonce,"nonce mismatch")
    require(r.get("schema")==SCHEMA and r.get("status")=="COMPLETED_BOUNDED_NATIVE_EXAMINATION","not a completed suite")
    require([r.get(k) for k in ("release_sha256","source_sha256","predictions_sha256")]==[RELEASE,SOURCE,PRED],"identity mismatch")
    require(r.get("projection_sha256")==digest({k:v for k,v in r.items() if k!="projection_sha256"}),"projection mismatch")
    require(r.get("physical_output") is False and r.get("native_matches")==218 and r.get("native_replays")==218,"scope or totals mismatch")
    rows=r["cases"];require(len(rows)==218 and [x["case_id"] for x in rows]==list(range(1,219)),"case identity mismatch")
    require([x["decision"] for x in rows]==["ALLOW"]*216+["REFUSE","HALT"],"decision mismatch")
    require(all(x["replay"]=="VERIFIED" and HEX.fullmatch(x["native_receipt_sha256"]) for x in rows),"receipt row mismatch")
    v=r["verification"];require([v[k] for k in ("fresh_process_verified","continuity_links_verified","reachability_commitment_matches","interface_in_envelope_matches","interface_counterfactual_matches")]==[218,180,18,54,72] and v["independent_third_party"] is False,"verification mismatch")
    s=r["summary"];require([s[k] for k in ("protected_targets_met","eager_targets_met","committed_branch_successes","COMMIT","NO_COMMIT","protected_critical_ticks","eager_critical_ticks","protected_ordinary_ticks","eager_ordinary_ticks","outside_re_resolutions")]==[48,28,45,15,3,5056,3614,5148,8199,36],"summary mismatch")
    e=r["enforcement"];require(e=={"native_replays":81,"destination_checks":174,"bound":45,"no_new_effect":129,"exact_destination_bindings":45,"native_predecessor_links":63,"physical_output":False,"independent_third_party":False} and HEX.fullmatch(r["enforcement_results_sha256"]) and HEX.fullmatch(r["enforcement_verification_sha256"]),"enforcement evidence mismatch")
    return {"enforcement_checks":174,"synthetic_formed":45,"no_new_effect":129,"status":"PUBLIC_NONCE_AND_REPORTED_RESULT_CONSISTENCY_ONLY","cases":218,"receipt_replays_reported":218,"essential_targets_met":48,"comparison":28,"physical_output":False}
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None
def main():
    p=argparse.ArgumentParser();p.add_argument("endpoint",nargs="?");p.add_argument("--token-file",type=Path);p.add_argument("--loopback",action="store_true");p.add_argument("--out",type=Path,default=Path("gen009-receipt.json"));p.add_argument("--verify",type=Path);p.add_argument("--nonce");a=p.parse_args()
    if a.verify:
        print(json.dumps(verify(json.loads(a.verify.read_bytes()),a.nonce),indent=2));return
    if not a.endpoint or not a.token_file:p.error("endpoint and token-file required")
    u=urlsplit(a.endpoint);require(u.hostname and not (u.username or u.password or u.query or u.fragment) and (u.scheme=="https" or a.loopback and u.scheme=="http" and u.hostname=="127.0.0.1"),"trusted HTTPS endpoint required")
    base=a.endpoint.rstrip("/");nonce=secrets.token_hex(32);token=a.token_file.read_text().strip();opener=build_opener(NoRedirect())
    def req(path,data=None):
        with opener.open(Request(base+path,data=data,headers={"Authorization":"Bearer "+token,"Content-Type":"application/json"}),timeout=15) as r:
            raw=r.read(262145);require(len(raw)<=262144,"response limit");return r.status,json.loads(raw)
    print("Examiner nonce:",nonce,flush=True);status,_=req("/api/examinations",json.dumps({"examiner_nonce":nonce}).encode());require(status==202,"not accepted")
    deadline=time.monotonic()+420
    while time.monotonic()<deadline:
        status,r=req("/api/examinations/"+nonce)
        if status==202:time.sleep(1);continue
        result=verify(r,nonce)
        with a.out.open("x") as f:json.dump(r,f,indent=2)
        print(json.dumps(result,indent=2));return
    raise TimeoutError("No completed receipt; HOLD")
if __name__=="__main__":main()
