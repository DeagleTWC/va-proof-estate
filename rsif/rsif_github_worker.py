#!/usr/bin/env python3
"""Single authorized GitHub-mediated RSIF examination; outbound HTTPS only."""
import importlib.util, json, os, pathlib, re, subprocess, sys, urllib.request
ISSUE=99
API="https://api.github.com/repos/DeagleTWC/va-proof-estate/issues/99"
PREFIX="RSIF_RESULT_V1"
FIXTURE="6007542b1ea0bb2cc7cf04bb51232f4447b837049e7397a091397b97a442b4e1"
def credential():
    tok=os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")
    if tok: return tok.strip()
    try:
        p=subprocess.run(["gh","auth","token"],capture_output=True,text=True,timeout=8)
        if p.returncode==0 and p.stdout.strip(): return p.stdout.strip()
    except (OSError,subprocess.TimeoutExpired): pass
    return None
def api(url,tok,data=None):
    headers={"Accept":"application/vnd.github+json","User-Agent":"RSIF-v1","X-GitHub-Api-Version":"2022-11-28"}
    if tok: headers["Authorization"]="Bearer "+tok
    if data is not None:
        headers["Content-Type"]="application/json"
        data=json.dumps(data).encode("utf-8")
    req=urllib.request.Request(url,data=data,headers=headers)
    with urllib.request.urlopen(req,timeout=25) as resp: return json.load(resp)
def run():
    print("Checking GitHub request #99...",flush=True)
    tok=credential()
    req=api(API,tok)
    if req.get("state")!="open" or req.get("number")!=ISSUE or req.get("user",{}).get("login","").lower()!="deagletwc" or "RSIF-LIVE-001" not in (req.get("body") or "") or FIXTURE not in (req.get("body") or ""):
        raise RuntimeError("Request authorization identity failed")
    comments=api(API+"/comments?per_page=100",tok)
    if any((c.get("body") or "").startswith(PREFIX) for c in comments):
        print("Receipt already published; no duplicate execution"); return
    script=pathlib.Path("/tmp/rsif_live_bridge.py")
    if not script.is_file(): raise RuntimeError("RSIF bridge file missing")
    spec=importlib.util.spec_from_file_location("rsif_bridge",script)
    bridge=importlib.util.module_from_spec(spec); spec.loader.exec_module(bridge)
    class Settings: pass
    s=Settings()
    s.app=pathlib.Path("/opt/va-medical/RSIF_v2_9_0_EXTERNAL_APPROVAL_CAMPAIGN_OPERATIONS/app")
    s.python=pathlib.Path("/opt/va-medical/venv/bin/python")
    s.fixture=bridge.locate_fixture(pathlib.Path("/opt/va-medical"),None)
    s.runs=pathlib.Path("/tmp/rsif-github-issue-99"); s.runs.mkdir(parents=True,exist_ok=True,mode=0o700)
    print("Executing verified synthetic fixture with native RSIF...",flush=True)
    native=bridge.execute(s)
    standing_record=native.get("standing_record") or {}
    standing=None
    if isinstance(standing_record,dict):
        for k in ("standing","standing_ceiling","final_standing","evidence_standing"):
            v=standing_record.get(k)
            if isinstance(v,str) and re.fullmatch("[A-Za-z0-9_-]{1,80}",v): standing=v; break
    public={
       "protocol":PREFIX,"request_issue":ISSUE,
       "run_id":native.get("run_id"),"status":native.get("status"),
       "fixture_id":native.get("fixture_id"),"fixture_sha256":native.get("fixture_sha256"),
       "native_exit_code":native.get("native_exit_code"),
       "artifact_sha256":native.get("artifact_sha256",{}),
       "standing":standing,"finished_utc":native.get("finished_utc"),
       "qualification":"SERVER_REPORTED_NATIVE_EXECUTION_NOT_INDEPENDENTLY_REPRODUCED",
       "replay_verified":False}
    comment=PREFIX+"\n"+"```json\n"+json.dumps(public,indent=2,sort_keys=True)+"\n```"
    if tok:
        posted=api(API+"/comments",tok,{"body":comment})
        print("Receipt published: "+posted.get("html_url","(URL unavailable)"),flush=True)
    else:
        print("GITHUB_WRITE_ACCESS_NOT_CONFIGURED; PUBLIC_SAFE_RESULT_FOR_CHAT_HANDOFF",flush=True)
        print(comment,flush=True)
    print("Result standing remains bounded; independently replayable status not asserted.",flush=True)
if __name__=="__main__":
    try: run()
    except Exception as e: print("NO-BIND: "+str(e),file=sys.stderr); sys.exit(1)
