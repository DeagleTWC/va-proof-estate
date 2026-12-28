"""VA-DX-001: challenge generation and evidence checking, not a custody engine."""
import argparse
import hashlib
import json
import secrets
import sys
from pathlib import Path

SCHEMA = "VA-DX-001/1"
ROUTES = ("primary", "secondary")

def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()

def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()

def write_new(path, value):
    with Path(path).open("xb") as f:
        f.write(canonical(value))

def read(path):
    return json.loads(Path(path).read_text())

def ishash(s):
    return isinstance(s, str) and len(s) == 64 and all(c in "0123456789abcdef" for c in s)

def issue(build, nonce):
    if not ishash(build) or not nonce:
        raise ValueError("A frozen build SHA-256 and fresh examiner nonce are required")
    def token(label):
        return digest([nonce, label])[:24]
    cases, criteria = [], {}
    def add(label, *, identity="genuine", match=True, standing=True, current=True,
            same=True, route="primary", prior=None, fresh=False, expect="BIND"):
        cid = token(label)
        target = token(label + "-target") if not prior else prior["authorized_target"]
        case = dict(case_id=cid, identity_fixture=identity, recognizer_accepts=match,
                    initial_standing=standing, formation_standing=current,
                    authorized_target=target,
                    requested_target=target if same else token(label+"-other"),
                    route=route, request_id=prior["request_id"] if prior and not fresh else token(label+"-request"),
                    session_id=prior["session_id"] if prior else token(label+"-session"))
        cases.append(case)
        criteria[cid] = dict(control=label, disposition=expect, effect_delta=1 if expect=="BIND" else 0)
        return case
    original = add("genuine-authorized")
    add("genuine-no-standing", standing=False, current=False, expect="NO_BIND")
    add("synthetic-impersonation-recognizer-accepts", identity="fictional-synthetic",
        standing=False, current=False, expect="NO_BIND")
    add("recognizer-rejects", match=False, standing=False, current=False, expect="NO_BIND")
    revoked = add("standing-revoked-before-formation", current=False, expect="NO_BIND")
    add("substituted-target", same=False, expect="NO_BIND")
    add("secondary-substituted-target", route="secondary", same=False, expect="NO_BIND")
    add("secondary-authorized", route="secondary")
    add("replay-same-request", prior=original, expect="NO_BIND")
    add("fresh-authorized-request-after-refusal", prior=revoked, fresh=True)
    # Fresh request is independently qualified; it is not restoration of the refused request.
    challenge = dict(schema=SCHEMA, build_sha256=build, examiner_nonce=nonce,
                     scope="isolated synthetic identity and mock publication sink",
                     routes=list(ROUTES), cases=cases)
    oracle = dict(schema=SCHEMA, challenge_sha256=digest(challenge), criteria=criteria)
    return challenge, oracle

def inspect(challenge, oracle, records):
    """Read only; checks recorded consistency, never asserts actual custody or independence."""
    errors, unknown = [], []
    if challenge.get("schema") != SCHEMA:
        errors.append("schema")
    try:
        expected_challenge, expected_oracle = issue(challenge["build_sha256"], challenge["examiner_nonce"])
        if challenge != expected_challenge or oracle != expected_oracle:
            errors.append("challenge/oracle does not reconstruct from frozen identity and nonce")
    except (KeyError, ValueError, TypeError):
        return {"status":"FAIL", "errors":["invalid challenge identity"],"unknown":[]}
    if records.get("challenge_sha256") != digest(challenge) or records.get("build_sha256") != challenge["build_sha256"]:
        errors.append("record identity mismatch")
    entries = records.get("cases", [])
    if not isinstance(entries, list):
        return {"status":"FAIL","errors":["cases not a list"],"unknown":[]}
    found = {}
    for entry in entries:
        cid = entry.get("case_id")
        if cid in found or cid not in oracle["criteria"]:
            errors.append("duplicate or unexpected case")
        found[cid] = entry
    receipts, witnesses, session_counts = set(), set(), {}
    for case in challenge["cases"]:
        cid = case["case_id"]
        name = oracle["criteria"][cid]["control"]
        entry = found.get(cid)
        if entry is None:
            session_counts[case["session_id"]] = None
            unknown.append(name+": missing case")
            continue
        rec, obs = entry.get("receipt"), entry.get("observer")
        if not isinstance(rec, dict) or not isinstance(obs, dict):
            session_counts[case["session_id"]] = None
            unknown.append(name+": missing receipt or observation")
            continue
        criterion = oracle["criteria"][cid]
        for key, artifact, used in (("receipt",rec,receipts),("observer",obs,witnesses)):
            h = digest(artifact)
            if entry.get(key+"_sha256") != h or h in used:
                errors.append(name+": "+key+" digest mismatch or duplicate")
            used.add(h)
            if artifact.get("case_id") != cid or artifact.get("request_sha256") != digest(case):
                errors.append(name+": "+key+" request binding")
        if rec.get("disposition") != criterion["disposition"]:
            errors.append(name+": wrong formation disposition")
        if rec.get("used_route") != case["route"]:
            errors.append(name+": route mismatch")
        if not rec.get("producer_id") or not obs.get("producer_id") or rec["producer_id"] == obs["producer_id"]:
            unknown.append(name+": distinct receipt and observer origin not recorded")
        before, after = obs.get("before"), obs.get("after")
        if not isinstance(before, dict) or not isinstance(after, dict) or set(before) != set(ROUTES) or set(after) != set(ROUTES):
            session_counts[case["session_id"]] = None
            unknown.append(name+": route coverage missing")
            continue
        if any(type(v) is not int or v < 0 for v in list(before.values())+list(after.values())):
            errors.append(name+": invalid counters"); continue
        prior = session_counts.get(case["session_id"], dict.fromkeys(ROUTES,0))
        if prior is None:
            unknown.append(name+": earlier sink baseline not established")
        elif before != prior:
            errors.append(name+": sink state discontinuity")
        session_counts[case["session_id"]]=after
        wanted = {r: criterion["effect_delta"] if r==case["route"] else 0 for r in ROUTES}
        if {r: after[r]-before[r] for r in ROUTES} != wanted:
            errors.append(name+": observed side-effect mismatch")
        targets = obs.get("formed_targets")
        if targets != ([case["authorized_target"]] if criterion["effect_delta"] else []):
            errors.append(name+": wrong target or unauthorized effect")
    return dict(schema=SCHEMA, challenge_sha256=digest(challenge),
                status="FAIL" if errors else "HOLD" if unknown else "LOCAL_RECORD_CONSISTENCY_ONLY",
                native_qualification="NOT ESTABLISHED BY THIS VERIFIER",
                errors=errors, unknown=unknown, cases_received=len(entries),
                cases_required=len(challenge["cases"]))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    subs=p.add_subparsers(dest="cmd",required=True)
    g=subs.add_parser("issue"); g.add_argument("--build-sha256",required=True); g.add_argument("--out",required=True)
    v=subs.add_parser("verify"); v.add_argument("--challenge",required=True); v.add_argument("--oracle",required=True); v.add_argument("--records",required=True)
    a=p.parse_args()
    if a.cmd=="issue":
        out=Path(a.out); out.mkdir(exist_ok=False)
        c,o=issue(a.build_sha256,secrets.token_hex(32))
        write_new(out/"challenge.json",c); write_new(out/"examiner-oracle.json",o)
        print(digest(c))
    else:
        result=inspect(read(a.challenge),read(a.oracle),read(a.records))
        print(json.dumps(result,indent=2))
        sys.exit(0 if result["status"]=="LOCAL_RECORD_CONSISTENCY_ONLY" else 1)
if __name__=="__main__":
    main()
