#!/usr/bin/env python3
"""RSIF public-safe repeatable GitHub examination broker v2.

GitHub hosts requests and receipts. The V.A. machine polls outbound; no inbound public service.
Authorized input is always the pinned synthetic fixture. No arbitrary data, commands or paths.
With GitHub write authorization receipts are posted automatically. Without it, receipts are printed for an operator-mediated GitHub handoff.
"""
import argparse
import datetime as dt
import importlib.util
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.github.com/repos/DeagleTWC/va-proof-estate"
FIXTURE_ID = "RSIF-SYNTHETIC-001"
FIXTURE_SHA = "6007542b1ea0bb2cc7cf04bb51232f4447b837049e7397a091397b97a442b4e1"
REQUEST_RE = re.compile(r"\ARSIF_REQUEST_V2\nfixture_id=RSIF-SYNTHETIC-001\nnonce=([a-f0-9]{64})\n?\Z")
APP = Path("/opt/va-medical/RSIF_v2_9_0_EXTERNAL_APPROVAL_CAMPAIGN_OPERATIONS/app")
PYTHON = Path("/opt/va-medical/venv/bin/python")
BRIDGE = Path("/tmp/rsif_live_bridge.py")
STATE = Path("/opt/va-medical/rsif-exam-queue-v2.sqlite3")
RUNS = Path("/opt/va-medical/rsif-exam-queue-v2-runs")
MAX_DAILY = 8
MAX_AUTHOR_DAILY = 2
MIN_RUN_INTERVAL_SEC = 120
POLL_SEC = 45

def credential():
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        return token.strip()
    try:
        result = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=8)
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        pass
    return None

def api(url, token, payload=None):
    headers = {"Accept":"application/vnd.github+json", "User-Agent":"VA-RSIF-examination-v2",
               "X-GitHub-Api-Version":"2022-11-28"}
    if token:
        headers["Authorization"]="Bearer "+token
    if payload is not None and not token:
        raise RuntimeError("Unauthenticated server may read public requests, but cannot post a GitHub comment")
    if payload is not None:
        headers["Content-Type"]="application/json"
        payload = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=payload, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)

def connect_db():
    STATE.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(str(STATE), timeout=20)
    db.execute("""CREATE TABLE IF NOT EXISTS jobs (
        issue INTEGER PRIMARY KEY, author TEXT NOT NULL, nonce TEXT NOT NULL,
        created INTEGER NOT NULL, state TEXT NOT NULL,
        public_result TEXT, reported_comment TEXT)""")
    db.commit()
    return db

def accepted_issue(issue):
    if "pull_request" in issue or issue.get("state")!="open":
        return None
    if not str(issue.get("title","")).startswith("RSIF examination:"):
        return None
    body = issue.get("body") or ""
    if len(body)>300:
        return None
    match = REQUEST_RE.fullmatch(body)
    if not match:
        return None
    user = issue.get("user") or {}
    author = user.get("login","")
    if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37})", author):
        return None
    if user.get("type")=="Bot":
        return None
    return {"issue":int(issue["number"]), "nonce":match.group(1), "author":author}

def load_bridge():
    if not BRIDGE.is_file():
        raise RuntimeError("Native bridge source absent on V.A.")
    spec = importlib.util.spec_from_file_location("rsif_live_bridge",str(BRIDGE))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def published_comments(issue, token):
    comments = api(API+"/issues/"+str(issue)+"/comments?per_page=100",token)
    return [item for item in comments if (item.get("body") or "").startswith("RSIF_RESULT_V2\n")
            and (item.get("user") or {}).get("login","").lower()=="deagletwc"]

def public_result(native, job):
    standing = None
    record = native.get("standing_record")
    if isinstance(record,dict):
        for key in ("standing","standing_ceiling","final_standing","evidence_standing"):
            val = record.get(key)
            if isinstance(val,str) and re.fullmatch(r"[A-Za-z0-9_-]{1,80}",val):
                standing=val
                break
    return {
        "protocol":"RSIF_RESULT_V2", "request_issue":job["issue"],
        "request_nonce":job["nonce"], "request_author":job["author"],
        "run_id":native.get("run_id"), "status":native.get("status"),
        "fixture_id":native.get("fixture_id"), "fixture_sha256":native.get("fixture_sha256"),
        "native_exit_code":native.get("native_exit_code"),
        "artifact_sha256":native.get("artifact_sha256",{}),
        "standing":standing, "finished_utc":native.get("finished_utc"),
        "replay_verified":False,
        "qualification":"SERVER_REPORTED_NATIVE_EXECUTION_NOT_INDEPENDENTLY_REPRODUCED"
    }

def comment_body(data):
    return "RSIF_RESULT_V2\n" + "```json\n" + json.dumps(data,sort_keys=True,indent=2) + "\n```"

def deliver(db, job, token):
    issue=job["issue"]
    if published_comments(issue,token):
        db.execute("UPDATE jobs SET state='posted' WHERE issue=?",(issue,))
        db.commit()
        return
    row=db.execute("SELECT public_result FROM jobs WHERE issue=?",(issue,)).fetchone()
    if not row or not row[0]:
        return
    data=json.loads(row[0])
    if not token:
        db.execute("UPDATE jobs SET state='handoff_ready' WHERE issue=?",(issue,))
        db.commit()
        print("PUBLIC_SAFE_RESULT_FOR_GITHUB_HANDOFF issue", issue, flush=True)
        print(comment_body(data), flush=True)
        return
    result=api(API+"/issues/"+str(issue)+"/comments",token,{"body":comment_body(data)})
    db.execute("UPDATE jobs SET state='posted', reported_comment=? WHERE issue=?",
               (result.get("html_url",""), issue))
    db.commit()
    print("RECEIPT_RETURNED:", result.get("html_url","(GitHub accepted)"),flush=True)

def process(db, job, token):
    issue=job["issue"]
    row=db.execute("SELECT state FROM jobs WHERE issue=?",(issue,)).fetchone()
    if not row:
        duplicate=db.execute("SELECT issue FROM jobs WHERE nonce=? AND issue<>? LIMIT 1",(job["nonce"],issue)).fetchone()
        if duplicate:
            print("NO-BIND duplicate request nonce: issue",issue,"already used by",duplicate[0],flush=True)
            return
    if row:
        if row[0] in ("pending_post","handoff_ready"):
            if published_comments(issue,token):
                db.execute("UPDATE jobs SET state='posted' WHERE issue=?",(issue,))
                db.commit()
            elif row[0]=="pending_post":
                deliver(db,job,token)
        return
    now=int(time.time())
    day_start=now-86400
    active=db.execute("SELECT count(*) FROM jobs WHERE created>=? AND state IN ('running','pending_post','handoff_ready','posted','unknown')",(day_start,)).fetchone()[0]
    author_active=db.execute("SELECT count(*) FROM jobs WHERE created>=? AND lower(author)=lower(?) AND state IN ('running','pending_post','posted','unknown')",(day_start,job["author"])).fetchone()[0]
    last=db.execute("SELECT max(created) FROM jobs").fetchone()[0]
    if active>=MAX_DAILY or author_active>=MAX_AUTHOR_DAILY or (last and now-last<MIN_RUN_INTERVAL_SEC):
        return
    # Claim first. An interrupted run remains UNKNOWN instead of being executed twice.
    db.execute("INSERT INTO jobs (issue,author,nonce,created,state) VALUES(?,?,?,?,?)",
               (issue,job["author"],job["nonce"],now,"running"))
    db.commit()
    try:
        bridge=load_bridge()
        class Settings: pass
        settings=Settings()
        settings.app=APP
        settings.python=PYTHON
        settings.runs=RUNS / ("issue-"+str(issue))
        settings.runs.mkdir(parents=True,exist_ok=True,mode=0o700)
        settings.fixture=bridge.locate_fixture(Path("/opt/va-medical"),None)
        print("NATIVE_RSIF_EXECUTION:", issue,flush=True)
        native=bridge.execute(settings)
        result=public_result(native,job)
        db.execute("UPDATE jobs SET state='pending_post',public_result=? WHERE issue=?",
                   (json.dumps(result,sort_keys=True),issue))
        db.commit()
        deliver(db,job,token)
    except Exception as error:
        current=db.execute("SELECT state FROM jobs WHERE issue=?",(issue,)).fetchone()
        # An executed run with a saved result may retry publishing; never rerun it.
        if current and current[0]=="running":
            db.execute("UPDATE jobs SET state='unknown' WHERE issue=?",(issue,))
            db.commit()
        print("NO-BIND issue",issue,type(error).__name__,str(error),file=sys.stderr,flush=True)

def sweep(db, token):
    # Get newest 100; no arbitrary request is executed without the exact fixed contract.
    issues=api(API+"/issues?state=open&per_page=100&sort=created&direction=desc",token)
    valid=[]
    for raw in issues:
        try:
            item=accepted_issue(raw)
            if item:
                valid.append(item)
        except (ValueError,KeyError,TypeError):
            continue
    for job in sorted(valid,key=lambda x:x["issue"]):
        process(db,job,token)
    return len(valid)

def main():
    parser=argparse.ArgumentParser(description="RSIF bounded repeatable GitHub examination queue")
    parser.add_argument("--once",action="store_true",help="One poll; does not stay running")
    args=parser.parse_args()
    token=credential()
    db=connect_db()
    print("RSIF_QUEUE_V2_READY | public GitHub read | fixed synthetic fixture",flush=True)
    if not token:
        print("MODE: PUBLIC_SAFE_MANUAL_RECEIPT_HANDOFF; no GitHub credentials required on V.A.",flush=True)
    while True:
        try:
            seen=sweep(db,token)
            print("Queue poll: %d authorized-format requests visible" % seen,flush=True)
        except (urllib.error.URLError, ValueError, OSError) as error:
            print("Queue access UNRESOLVED:",type(error).__name__,flush=True)
        if args.once:
            return
        time.sleep(POLL_SEC)

if __name__=="__main__":
    try:
        main()
    except Exception as error:
        print("RSIF_QUEUE_V2_NO_BIND:",str(error),file=sys.stderr)
        sys.exit(1)
