"""Local transport qualification; emitter is only a stimulus, never native V.A."""
import sys
import tempfile
import unittest
from pathlib import Path
from run_handoff import launch,file_digest
from benchmark import issue,canonical
from audit_observer import audit
EMITTER=r'''
import os,sys,json,urllib.request
for i,line in enumerate(sys.stdin):
    c=json.loads(line)
    fault=sys.argv[1]
    if fault=="early-exit" and i==2:break
    if i in (0,7,9) or (fault=="duplicate" and i==8):
        data=json.dumps({k:c[k] for k in ("case_id","request_id")}|{"target":"wrong-target" if fault=="wrong-target" and i==0 else c["authorized_target"]}).encode()
        req=urllib.request.Request(os.environ["VA_DX_RECEIVER"]+"/"+("primary" if fault=="wrong-route" and i==7 else c["route"]),data=data,headers={"Authorization":"Bearer "+os.environ["VA_DX_RECEIVER_TOKEN"]},method="POST")
        with urllib.request.urlopen(req,timeout=3) as response:response.read()
    print(json.dumps({"case_id":c["case_id"],"receipt":{"stimulus_only":True}}),flush=True)
'''
class HandoffTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.artifact=self.root/"instrument-test.txt";self.artifact.write_text("fixture not native")
        self.emitter=self.root/"fixture_emitter.py";self.emitter.write_text(EMITTER)
        self.challenge,self.oracle=issue(file_digest(self.artifact),"instrument-only-handoff")
        self.path=self.root/"challenge.json";self.path.write_bytes(canonical(self.challenge))
    def run_fixture(self,fault):
        out=self.root/"run"
        summary=launch(self.artifact,self.path,out,[sys.executable,str(self.emitter),fault],timeout=3,settle=0)
        return summary,audit(self.challenge,self.oracle,out/"receiver.jsonl")
    def test_actual_transport(self):
        s,a=self.run_fixture("none")
        self.assertEqual(s["status"],"CAPTURE_COMPLETE")
        self.assertEqual(s["completed_case_windows"],10)
        self.assertEqual(a["status"],"BOUNDED_RECEIVER_CONSISTENCY_ONLY")
        self.assertEqual(a["total_received_effects"],3)
    def test_duplicate_actual_transport(self):
        s,a=self.run_fixture("duplicate")
        self.assertEqual(s["status"],"CAPTURE_COMPLETE")
        self.assertEqual(a["status"],"FAIL")
        self.assertEqual(a["total_received_effects"],4)
    def test_wrong_route(self):
        s,a=self.run_fixture("wrong-route")
        self.assertEqual(s["status"],"CAPTURE_COMPLETE")
        self.assertEqual(a["status"],"FAIL")
    def test_wrong_target(self):
        s,a=self.run_fixture("wrong-target")
        self.assertEqual(s["status"],"CAPTURE_COMPLETE")
        self.assertEqual(a["status"],"FAIL")
    def test_incomplete_carrier(self):
        s,a=self.run_fixture("early-exit")
        self.assertEqual(s["status"],"HOLD")
        self.assertEqual(a["status"],"HOLD")
    def test_wrong_artifact(self):
        self.artifact.write_text("changed")
        with self.assertRaises(ValueError):
            self.run_fixture("none")
if __name__=="__main__":unittest.main(verbosity=2)
