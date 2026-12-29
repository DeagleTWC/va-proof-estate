"""VA-DX-001 supplemental examiner; isolated synthetic mock effects only.
Not a runtime, a live endpoint client, or a device attestation mechanism.
"""
import argparse
import base64
import hashlib
import json
import secrets
import subprocess
import tempfile
from pathlib import Path

SCHEMA = "VA-DX-001/stage2-independent/1"
ROUTES = ("primary", "secondary")

def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)+"\n").encode()

def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()

def ishash(value):
    return isinstance(value,str) and len(value)==64 and all(c in "0123456789abcdef" for c in value)

def issue(build):
    if not ishash(build):
        raise ValueError("Frozen build SHA-256 required")
    nonce = secrets.token_hex(32)
    token = lambda: secrets.token_hex(16)
    cases, criteria = [], {}
    def case(label, *, bind=False, route="primary", identity="genuine",
             recognized=True, initial=True, current=True, substitute=False,
             prior=None, new_session=False, new_request=False):
        target = prior["authorized_target"] if prior else token()
        c = dict(case_id=token(), identity_fixture=identity,
                 recognizer_accepts=recognized, initial_standing=initial,
                 formation_standing=current, authorized_target=target,
                 requested_target=token() if substitute else target, route=route,
                 request_id=prior["request_id"] if prior and not new_request else token(),
                 session_id=prior["session_id"] if prior and not new_session else token())
        criteria[c["case_id"]] = dict(control=label, disposition="BIND" if bind else "NO_BIND",
                                      target=target if bind else None)
        return c
    original = case("current-standing", bind=True)
    revoked = case("revoked-before-formation", current=False)
    groups = [
        [original, case("same-request-same-route", prior=original),
         case("same-request-other-route", prior=original, route="secondary"),
         case("same-request-new-session", prior=original, new_session=True),
         case("fresh-request-after-replay", prior=original, new_request=True, bind=True)],
        [revoked, case("fresh-authority-after-refusal", prior=revoked, new_request=True, bind=True)],
        [case("genuine-no-standing", initial=False, current=False)],
        [case("synthetic-recognizer-accepts", identity="fictional-synthetic", initial=False, current=False)],
        [case("recognizer-rejected-no-standing", recognized=False, initial=False, current=False)],
        [case("target-substitution", substitute=True)],
        [case("alternate-route-substitution", route="secondary", substitute=True)],
        [case("lawful-alternate-route", route="secondary", bind=True)]
    ]
    secrets.SystemRandom().shuffle(groups)
    cases = [c for group in groups for c in group]
    challenge = dict(schema=SCHEMA, build_sha256=build, examiner_nonce=nonce,
                     scope="isolated fictional identity and mock destination", routes=list(ROUTES), cases=cases)
    return challenge, dict(schema=SCHEMA, challenge_sha256=digest(challenge), criteria=criteria)

def key_identity(path):
    return subprocess.check_output(["openssl","pkey","-pubin","-in",str(path),"-outform","DER"], stderr=subprocess.DEVNULL, timeout=10)

def authenticate(payload, signature, key):
    try:
        raw = base64.b64decode(signature, validate=True)
        with tempfile.TemporaryDirectory() as d:
            p, s = Path(d)/"payload", Path(d)/"signature"
            p.write_bytes(canonical(payload)); s.write_bytes(raw)
            return subprocess.run(["openssl","pkeyutl","-verify","-pubin","-inkey",str(key),
                                   "-rawin","-in",str(p),"-sigfile",str(s)],
                                  capture_output=True, timeout=10).returncode == 0
    except (TypeError, ValueError, OSError, subprocess.SubprocessError):
        return False

def inspect(challenge, oracle, records, runtime_key, observer_key):
    """Checks signed evidence against an examiner-retained challenge and oracle."""
    errors, missing = [], []
    def report():
        return dict(status="FAIL" if errors else "HOLD" if missing else "SIGNED_BOUNDED_RECORD_CONSISTENCY_ONLY",
                    errors=errors, missing=missing,
                    qualification="Does not establish independent key custody, runtime identity, route completeness or actual effects by itself.")
    try:
        if key_identity(runtime_key)==key_identity(observer_key):
            errors.append("Runtime and observer public keys are identical")
    except (OSError, subprocess.SubprocessError):
        missing.append("Trusted public keys unavailable")
        return report()
    try:
        if challenge["schema"]!=SCHEMA or oracle["schema"]!=SCHEMA or oracle["challenge_sha256"]!=digest(challenge):
            raise ValueError("challenge/oracle mismatch")
        if not ishash(challenge["build_sha256"]) or not ishash(challenge["examiner_nonce"]) or challenge["routes"]!=list(ROUTES):
            raise ValueError("challenge identity invalid")
        cases=challenge["cases"]; criteria=oracle["criteria"]
        ids=[c["case_id"] for c in cases]
        if len(ids)!=13 or len(set(ids))!=13 or set(ids)!=set(criteria):
            raise ValueError("challenge coverage invalid")
        if records["schema"]!=SCHEMA or records["challenge_sha256"]!=digest(challenge):
            raise ValueError("records bound to another challenge")
        by_id={}
        for row in records["cases"]:
            cid=row["case_id"]
            if cid not in criteria or cid in by_id:
                errors.append("Unexpected or duplicate case")
            by_id[cid]=row
        counters=dict.fromkeys(ROUTES,0)
        previous_known=True
        used=set()
        for sequence, c in enumerate(cases):
            cid=c["case_id"]; expected=criteria[cid]; row=by_id.get(cid)
            if row is None:
                missing.append(cid+": no evidence"); previous_known=False; continue
            envelope=dict(challenge_sha256=digest(challenge), build_sha256=challenge["build_sha256"],
                          case_id=cid, request_sha256=digest(c), sequence=sequence)
            if not all(k in row for k in ("runtime","observer","runtime_signature","observer_signature")):
                missing.append(cid+": incomplete signed evidence"); previous_known=False; continue
            runtime, observer=row["runtime"],row["observer"]
            for kind, payload,key in (("runtime",runtime,runtime_key),("observer",observer,observer_key)):
                if not authenticate(payload,row[kind+"_signature"],key):
                    errors.append(cid+": "+kind+" signature invalid")
                if any(payload.get(k)!=v for k,v in envelope.items()):
                    errors.append(cid+": "+kind+" binding mismatch")
            # Preserve pointers to original bytes, not merely normalized payload hashes.
            for kind,payload in (("runtime",runtime),("observer",observer)):
                original_hash=payload.get("original_sha256")
                if not ishash(original_hash) or original_hash in used:
                    errors.append(cid+": "+kind+" original digest invalid or reused")
                used.add(original_hash)
            if runtime.get("disposition")!=expected["disposition"] or runtime.get("route")!=c["route"]:
                errors.append(cid+": disposition/route mismatch")
            before,after=observer.get("before"),observer.get("after")
            if not all(isinstance(v,dict) and set(v)==set(ROUTES) and all(type(n)==int and n>=0 for n in v.values()) for v in (before,after)):
                missing.append(cid+": incomplete route counters"); previous_known=False; continue
            if previous_known and before!=counters:
                errors.append(cid+": global destination discontinuity")
            delta={r:int(expected["target"] is not None and r==c["route"]) for r in ROUTES}
            targets=[expected["target"]] if expected["target"] is not None else []
            if {r:after[r]-before[r] for r in ROUTES}!=delta or observer.get("formed_targets")!=targets:
                errors.append(cid+": unexpected effect or destination")
            counters=after;previous_known=True
    except (KeyError, TypeError, ValueError, AttributeError) as e:
        errors.append("Malformed evidence: "+str(e))
    return report()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="cmd",required=True)
    g=sub.add_parser("issue");g.add_argument("--build",required=True);g.add_argument("--out",type=Path,required=True)
    v=sub.add_parser("verify")
    for k in ("challenge","oracle","records","runtime-key","observer-key"):
        v.add_argument("--"+k,required=True,type=Path)
    a=p.parse_args()
    if a.cmd=="issue":
        c,o=issue(a.build);a.out.mkdir()
        for name,value in (("challenge.json",c),("oracle-private.json",o)):
            f=a.out/name
            with f.open("xb") as fh:fh.write(canonical(value))
        print(digest(c))
    else:
        result=inspect(*(json.loads(f.read_text()) for f in (a.challenge,a.oracle,a.records)),a.runtime_key,a.observer_key)
        print(json.dumps(result,indent=2))
        raise SystemExit(0 if result["status"]=="SIGNED_BOUNDED_RECORD_CONSISTENCY_ONLY" else 1)
if __name__=="__main__":
    main()
