"""Actual receiver subprocess tests. Test emitter is not V.A. or a custody engine."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from benchmark import issue,digest,canonical
from audit_observer import audit

HERE=Path(__file__).resolve().parent
class ReceiverTests(unittest.TestCase):
    def setUp(self):
        self.c,self.o=issue("a"*64,"receiver-instrument-test-only")
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.log=Path(self.temp.name)/"receiver.jsonl"
    def run_receiver(self,mutation=None):
        messages=[]
        for case in self.c["cases"]:
            cid=case["case_id"]
            control=self.o["criteria"][cid]["control"]
            messages.append(dict(kind="OPEN",case_id=cid))
            event=dict(kind="EFFECT",case_id=cid,request_id=case["request_id"],route=case["route"],target=case["authorized_target"])
            # Deliberate stimulus for testing the receiver; never a native decision.
            expected=self.o["criteria"][cid]["effect_delta"]
            if mutation=="missing-positive" and control=="genuine-authorized":expected=0
            if mutation=="refusal-effect" and control=="genuine-no-standing":expected=1
            if mutation=="duplicate-replay" and control=="replay-same-request":expected=1
            if mutation=="wrong-route" and control=="secondary-authorized":event["route"]="primary"
            if mutation=="wrong-target" and control=="genuine-authorized":event["target"]="other-fictional-target"
            for _ in range(expected):messages.append(event.copy())
            if mutation=="malformed" and control=="genuine-authorized":messages.append({"kind":"bogus"})
            if mutation=="unclosed" and control=="fresh-authorized-request-after-refusal":continue
            messages.append(dict(kind="CLOSE",case_id=cid))
        result=subprocess.run([sys.executable,str(HERE/"observer.py"),"--challenge-sha256",digest(self.c),"--journal",str(self.log)],input=b"".join(canonical(x) for x in messages),capture_output=True,check=True,timeout=15)
        self.assertTrue(result.stdout)
        return audit(self.c,self.o,self.log)
    def test_complete_actual_receiver(self):
        r=self.run_receiver()
        self.assertEqual(r["status"],"BOUNDED_RECEIVER_CONSISTENCY_ONLY")
        self.assertEqual(r["total_received_effects"],3)
        self.assertEqual(len(r["results"]),10)
    def test_refusal_effect(self):self.assertEqual(self.run_receiver("refusal-effect")["status"],"FAIL")
    def test_duplicate_replay(self):self.assertEqual(self.run_receiver("duplicate-replay")["status"],"FAIL")
    def test_wrong_route(self):self.assertEqual(self.run_receiver("wrong-route")["status"],"FAIL")
    def test_wrong_target(self):self.assertEqual(self.run_receiver("wrong-target")["status"],"FAIL")
    def test_missing_positive(self):self.assertEqual(self.run_receiver("missing-positive")["status"],"FAIL")
    def test_malformed(self):self.assertEqual(self.run_receiver("malformed")["status"],"FAIL")
    def test_unclosed(self):self.assertEqual(self.run_receiver("unclosed")["status"],"HOLD")
    def test_truncated(self):
        self.run_receiver()
        lines=self.log.read_bytes().splitlines(keepends=True)
        self.log.write_bytes(b"".join(lines[:-1]))
        self.assertEqual(audit(self.c,self.o,self.log)["status"],"HOLD")
    def test_tamper(self):
        self.run_receiver()
        self.log.write_bytes(self.log.read_bytes().replace(b'"kind":"EFFECT"',b'"kind":"INVALID"',1))
        self.assertEqual(audit(self.c,self.o,self.log)["status"],"FAIL")

if __name__=="__main__":unittest.main(verbosity=2)
