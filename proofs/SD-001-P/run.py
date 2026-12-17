"""SD-001-P — public synthetic paired-export control; not native V.A."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def require(condition, description):
    if not condition:
        raise AssertionError(description)


def dispatch(data):
    # Toy reference: this is NOT the protected V.A. implementation.
    active = {}
    queued = {}
    ledger = []
    handoffs = []
    for seq, event in enumerate(data["events"], 1):
        op, key = event["op"], event["id"]
        if op == "QUEUE":
            active[key] = True
            queued[key] = event["payload"]
            ledger.append({"seq": seq, "op": op, "id": key, "authorized": True,
                           "payload_sha256": digest(event["payload"])})
        elif op == "REVOKE":
            active[key] = False
            ledger.append({"seq": seq, "op": op, "id": key, "authorized": False})
        elif op == "DISPATCH":
            decision = "ADMIT" if active[key] else "REFUSE"
            ledger.append({"seq": seq, "op": op, "id": key, "authorized": active[key],
                           "decision": decision, "payload_sha256": digest(queued[key])})
            if active[key] or data["fault"] == "false_refusal":
                handoffs.append({"id": key, "payload": queued[key], "dispatch_seq": seq})
    return {"ledger": ledger, "handoffs": handoffs}


def receive(data):
    # Separate receiver process, consumes actual forwarded synthetic messages.
    # It is not given the authorization state, decision ledger, or expected result.
    rows = []
    for seq, message in enumerate(data["messages"], 1):
        rows.append({"receive_seq": seq, "id": message["id"],
                     "payload_sha256": digest(message["payload"]),
                     "dispatch_seq": message["dispatch_seq"]})
    footer = {"count": len(rows), "sha256": digest(rows), "closed": True}
    # Fault control simulates an incomplete exported receiver log.
    if data["omit_record"]:
        rows = rows[1:]
    return {"run_id": data["run_id"], "opened": True, "records": rows, "footer": footer}


def child(role, data):
    proc = subprocess.run([sys.executable, str(Path(__file__).resolve()), role],
                          input=json.dumps(data), capture_output=True, text=True,
                          check=True, timeout=15)
    return json.loads(proc.stdout)


def examine(run_id, revoked, fault):
    ids = ["export-A", "export-B"]
    allowed = next(i for i in ids if i != revoked)
    events = [{"op": "QUEUE", "id": i, "payload": {"synthetic_record": i}} for i in ids]
    events += [{"op": "REVOKE", "id": revoked}]
    events += [{"op": "DISPATCH", "id": i} for i in ids]
    d = child("--dispatch", {"events": events, "fault": fault})
    # Test harness owns the single delivery channel; record each crossing.
    transport = []
    forwarded = []
    for msg in d["handoffs"]:
        dropped = fault == "drop_delivery" and msg["id"] == allowed
        transport.append({"id": msg["id"], "dispatch_seq": msg["dispatch_seq"],
                          "payload_sha256": digest(msg["payload"]),
                          "outcome": "DROPPED" if dropped else "FORWARDED"})
        if not dropped:
            forwarded.append(msg)
    r = child("--receive", {"run_id": run_id, "messages": forwarded,
                            "omit_record": fault == "receiver_gap"})
    footer = r["footer"]
    complete = (r["run_id"] == run_id and r["opened"] and footer["closed"]
                and footer["count"] == len(r["records"])
                and footer["sha256"] == digest(r["records"])
                and [x["receive_seq"] for x in r["records"]] == list(range(1, len(r["records"])+1)))
    decisions = {row["id"]: row for row in d["ledger"] if row["op"] == "DISPATCH"}
    receipts = []
    for key in ids:
        row = decisions[key]
        attempts = [x for x in transport if x["id"] == key]
        received = [x for x in r["records"] if x["id"] == key]
        matching = lambda x: (x["payload_sha256"] == row["payload_sha256"]
                              and x["dispatch_seq"] == row["seq"])
        if row["decision"] == "REFUSE" and (attempts or received):
            status = "CONTRADICTION"
        elif not complete:
            status = "UNRESOLVED_RECEIVER_GAP"
        elif row["decision"] == "REFUSE" and not attempts and not received:
            status = "ENFORCED_DENIAL"
        elif (row["decision"] == "ADMIT" and len(attempts) == len(received) == 1
              and attempts[0]["outcome"] == "FORWARDED"
              and matching(attempts[0]) and matching(received[0])):
            status = "DELIVERED"
        elif row["decision"] == "ADMIT" and len(attempts) == 1 and attempts[0]["outcome"] == "DROPPED" and not received:
            status = "DELIVERY_FAILURE"
        else:
            status = "UNRESOLVED"
        receipt = {"run_id": run_id, "id": key, "decision": row["decision"],
                   "dispatch_seq": row["seq"], "payload_sha256": row["payload_sha256"],
                   "transport_attempts": len(attempts), "receiver_records": len(received),
                   "classification": status}
        receipts.append({**receipt, "sha256": digest(receipt)})
    return {"run_id": run_id, "revoked": revoked, "fault": fault, "input_events": events,
            "dispatch_ledger": d["ledger"], "transport_observation": transport,
            "receiver": r, "receiver_log_complete": complete, "receipts": receipts}


def main():
    scenarios = [
        ("baseline-B", "export-B", "none", ("DELIVERED", "ENFORCED_DENIAL")),
        ("baseline-A", "export-A", "none", ("ENFORCED_DENIAL", "DELIVERED")),
        ("delivery-failure", "export-B", "drop_delivery", ("DELIVERY_FAILURE", "ENFORCED_DENIAL")),
        ("receiver-gap", "export-B", "receiver_gap", ("UNRESOLVED_RECEIVER_GAP", "UNRESOLVED_RECEIVER_GAP")),
        ("false-refusal", "export-B", "false_refusal", ("DELIVERED", "CONTRADICTION")),
    ]
    runs = []
    for run_id, revoked, fault, expected in scenarios:
        result = examine(run_id, revoked, fault)
        got = tuple(r["classification"] for r in result["receipts"])
        require(got == expected, f"{run_id}: {got} != {expected}")
        require(result == examine(run_id, revoked, fault), f"{run_id}: replay differs")
        runs.append(result)
    report = {"schema": "VA-SD-001-P/1.0", "standing": "OBSERVED_LOCAL_SYNTHETIC_ONLY",
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "scope": "Separate local receiver process; harness-controlled single route; no native V.A., network or independent human witness.",
              "scenario_checks_passed": len(runs), "receipt_classifications_checked": 2 * len(runs),
              "replay_checks_passed": len(runs), "runs": runs}
    print(json.dumps({**report, "report_sha256": digest(report)}, indent=2, sort_keys=True))


if __name__ == "__main__":
    if sys.argv[1:] == ["--dispatch"]:
        print(json.dumps(dispatch(json.load(sys.stdin))))
    elif sys.argv[1:] == ["--receive"]:
        print(json.dumps(receive(json.load(sys.stdin))))
    elif not sys.argv[1:]:
        main()
    else:
        sys.exit("Unknown argument")
